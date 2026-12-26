import { useState } from 'react'

import { api } from '../api.js'
import Formulir from '../komponen/Formulir.jsx'
import Tabel from '../komponen/Tabel.jsx'
import { DATA_DIRI, KATA_SANDI_BARU } from '../kolom.js'
import { useData } from '../useData.js'

const TABEL = [
  { judul: 'Nama', isi: (d) => d.nama },
  { judul: 'Email', isi: (d) => d.email },
  { judul: 'Kontak', isi: (d) => d.kontak },
  { judul: 'Kota', isi: (d) => d.kota },
  { judul: 'Spesialisasi', isi: (d) => d.spesialisasi || '-' },
  { judul: 'Status', isi: (d) => (d.disetujui ? 'Disetujui' : 'Menunggu persetujuan') },
]
const KOLOM = [...DATA_DIRI, { nama: 'spesialisasi', label: 'Spesialisasi' }]

export default function KelolaDokter() {
  const { data, galat, setGalat, muat } = useData('dokter/')
  const [diubah, setDiubah] = useState(null) // null = tertutup, {} = dokter baru

  const jalankan = (janji) => janji.then(muat).catch((g) => setGalat(g.message))

  async function simpan(isi) {
    if (diubah.id) await api(`dokter/${diubah.id}/`, 'PATCH', isi)
    else await api('dokter/', 'POST', isi)
    setDiubah(null)
    await muat()
  }

  if (diubah) {
    return (
      <div className="sempit">
        <h1>{diubah.id ? 'Ubah dokter' : 'Tambah dokter'}</h1>
        <Formulir kolom={diubah.id ? KOLOM : [...KOLOM, ...KATA_SANDI_BARU]} awal={diubah} onKirim={simpan} onBatal={() => setDiubah(null)} />
      </div>
    )
  }
  return (
    <>
      <h1>Dokter</h1>
      {galat && <div className="alert alert-danger" role="alert">{galat}</div>}
      <button className="btn btn-primary mb-3" onClick={() => setDiubah({})}>Tambah dokter</button>
      {data && (
        <Tabel kolom={TABEL} data={data} tindakan={(d) => (
          <>
            <button className={`btn btn-sm ${d.disetujui ? 'btn-outline-secondary' : 'btn-success'}`}
              onClick={() => jalankan(api(`dokter/${d.id}/`, 'PATCH', { disetujui: !d.disetujui }))}>
              {d.disetujui ? 'Cabut persetujuan' : 'Setujui'}
            </button>
            <button className="btn btn-sm btn-outline-primary" onClick={() => setDiubah(d)}>Ubah</button>
            <button className="btn btn-sm btn-outline-danger"
              onClick={() => window.confirm(`Hapus ${d.nama} beserta akunnya secara permanen?`) && jalankan(api(`dokter/${d.id}/`, 'DELETE'))}>Hapus</button>
          </>
        )} />
      )}
    </>
  )
}
