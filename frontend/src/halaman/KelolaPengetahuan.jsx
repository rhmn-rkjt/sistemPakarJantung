import { useState } from 'react'

import { api } from '../api.js'
import Formulir from '../komponen/Formulir.jsx'
import Tabel from '../komponen/Tabel.jsx'
import { useData } from '../useData.js'

const yaTidak = (nilai) => (nilai ? 'Ya' : 'Tidak')
const pilihan = (daftar) => daftar.map((d) => [d.kode, `${d.kode} - ${d.nama}`])

const kesimpulan = (a) => a.ke_fakta ?? a.ke_penyakit

/** Tiga jenis data dengan alur yang sama: tabel, tambah, ubah, dan hapus. */
function buatTab(fakta, penyakit) {
  const antara = fakta.filter((f) => f.jenis === 'antara')
  return {
    aturan: {
      judul: 'Aturan',
      tabel: [
        { judul: 'Kode', isi: (a) => a.kode },
        { judul: 'Jika (IF)', isi: (a) => a.premis.join(' DAN ') },
        { judul: 'Maka (THEN)', isi: kesimpulan },
        { judul: 'Divalidasi', isi: (a) => yaTidak(a.divalidasi) },
        { judul: 'Sumber', isi: (a) => a.sumber || '-' },
      ],
      kolom: [
        { nama: 'kode', label: 'Kode aturan' },
        { nama: 'premis', label: 'Premis (semua harus terpenuhi)', tipe: 'multi', pilihan: pilihan(fakta), bantuan: 'Tahan Ctrl untuk memilih lebih dari satu.' },
        { nama: 'kesimpulan', label: 'Kesimpulan', tipe: 'select', pilihan: pilihan([...antara, ...penyakit]) },
        { nama: 'sumber', label: 'Sumber (pakar atau pedoman klinis)', wajib: false },
        { nama: 'divalidasi', label: 'Sudah divalidasi pakar', tipe: 'checkbox' },
      ],
      keFormulir: (a) => ({ ...a, kesimpulan: a.id ? kesimpulan(a) : '' }),
      keApi: ({ kesimpulan: kode, ...a }) => {
        const keFakta = antara.some((f) => f.kode === kode)
        return { ...a, ke_fakta: keFakta ? kode : null, ke_penyakit: keFakta ? null : kode }
      },
    },
    fakta: {
      judul: 'Gejala dan fakta',
      tabel: [
        { judul: 'Kode', isi: (f) => f.kode },
        { judul: 'Nama', isi: (f) => f.nama },
        { judul: 'Jenis', isi: (f) => (f.jenis === 'gejala' ? 'Gejala' : 'Fakta antara') },
        { judul: 'Tanda bahaya', isi: (f) => yaTidak(f.tanda_bahaya) },
      ],
      kolom: [
        { nama: 'kode', label: 'Kode' },
        { nama: 'nama', label: 'Nama' },
        { nama: 'jenis', label: 'Jenis', tipe: 'select', pilihan: [['gejala', 'Gejala'], ['antara', 'Fakta antara']] },
        { nama: 'tanda_bahaya', label: 'Tanda bahaya (arahkan pasien ke IGD)', tipe: 'checkbox' },
      ],
    },
    penyakit: {
      judul: 'Penyakit dan ICD-10',
      tabel: [
        { judul: 'Kode', isi: (p) => p.kode },
        { judul: 'Nama', isi: (p) => p.nama },
        { judul: 'ICD-10', isi: (p) => p.icd10 },
        { judul: 'Istilah ICD-10', isi: (p) => p.nama_icd10 },
        { judul: 'Darurat', isi: (p) => yaTidak(p.darurat) },
      ],
      kolom: [
        { nama: 'kode', label: 'Kode' },
        { nama: 'nama', label: 'Nama' },
        { nama: 'icd10', label: 'Kode ICD-10' },
        { nama: 'nama_icd10', label: 'Istilah ICD-10' },
        { nama: 'keterangan', label: 'Keterangan', tipe: 'textarea' },
        { nama: 'saran', label: 'Saran', tipe: 'textarea' },
        { nama: 'darurat', label: 'Keadaan darurat', tipe: 'checkbox' },
      ],
    },
  }
}

export default function KelolaPengetahuan() {
  const sumber = { aturan: useData('aturan/'), fakta: useData('fakta/'), penyakit: useData('penyakit/') }
  const [aktif, setAktif] = useState('aturan')
  const [diubah, setDiubah] = useState(null)
  const semua = Object.values(sumber)
  const galat = semua.map((s) => s.galat).find(Boolean)

  if (!semua.every((s) => s.data)) return galat ? <div className="alert alert-danger">{galat}</div> : <p>Memuat...</p>

  const tab = buatTab(sumber.fakta.data, sumber.penyakit.data)
  const t = tab[aktif]
  const muatSemua = () => Promise.all(semua.map((s) => s.muat()))

  async function simpan(isi) {
    const data = t.keApi ? t.keApi(isi) : isi
    if (diubah.id) await api(`${aktif}/${diubah.id}/`, 'PATCH', data)
    else await api(`${aktif}/`, 'POST', data)
    setDiubah(null)
    await muatSemua()
  }

  function hapus(b) {
    if (!window.confirm(`Hapus ${b.kode} secara permanen?`)) return
    api(`${aktif}/${b.id}/`, 'DELETE').then(muatSemua).catch((g) => sumber[aktif].setGalat(g.message))
  }

  return (
    <>
      <h1>Basis pengetahuan</h1>
      <ul className="nav nav-tabs mb-3">
        {Object.entries(tab).map(([kunci, { judul }]) => (
          <li className="nav-item" key={kunci}>
            <button className={`nav-link ${aktif === kunci ? 'active' : ''}`} onClick={() => { setAktif(kunci); setDiubah(null) }}>{judul}</button>
          </li>
        ))}
      </ul>
      {galat && <div className="alert alert-danger" role="alert">{galat}</div>}
      {diubah ? (
        <div className="sempit">
          <h2>{diubah.id ? `Ubah ${diubah.kode}` : 'Tambah data'}</h2>
          <Formulir kolom={t.kolom} awal={t.keFormulir ? t.keFormulir(diubah) : diubah} onKirim={simpan} onBatal={() => setDiubah(null)} />
        </div>
      ) : (
        <>
          <button className="btn btn-primary mb-3" onClick={() => setDiubah({})}>Tambah</button>
          <Tabel key={aktif} kolom={t.tabel} data={sumber[aktif].data} tindakan={(b) => (
            <>
              <button className="btn btn-sm btn-outline-primary" onClick={() => setDiubah(b)}>Ubah</button>
              <button className="btn btn-sm btn-outline-danger" onClick={() => hapus(b)}>Hapus</button>
            </>
          )} />
        </>
      )}
    </>
  )
}
