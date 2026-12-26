import { Fragment } from 'react'
import { useNavigate, useParams } from 'react-router-dom'

import { useAkun } from '../akun.jsx'
import { api } from '../api.js'
import { tanggal } from '../format.js'
import Formulir from '../komponen/Formulir.jsx'
import { useData } from '../useData.js'

const KOLOM_VERIFIKASI = [
  { nama: 'diagnosis_dokter', label: 'Diagnosis dokter' },
  { nama: 'icd10_dokter', label: 'Kode ICD-10 final' },
  { nama: 'catatan', label: 'Catatan', tipe: 'textarea', wajib: false },
]

export default function HasilKonsultasi() {
  const { id } = useParams()
  const { akun } = useAkun()
  const { data: k, setData, galat, setGalat } = useData(`konsultasi/${id}/`)
  const pindah = useNavigate()

  if (!k) return galat ? <div className="alert alert-danger">{galat}</div> : <p>Memuat...</p>

  async function hapus() {
    if (!window.confirm('Hapus data konsultasi ini secara permanen?')) return
    try {
      await api(`konsultasi/${id}/`, 'DELETE')
      pindah('/konsultasi')
    } catch (g) {
      setGalat(g.message)
    }
  }

  const awal = k.icd10_dokter ? k : { diagnosis_dokter: k.hasil[0]?.nama, icd10_dokter: k.hasil[0]?.icd10 }

  return (
    <>
      <h1>Hasil konsultasi</h1>
      <p>{akun.peran === 'dokter' && `${k.nama_pasien} · `}{tanggal(k.dibuat)} · {k.status_teks}</p>
      {galat && <div className="alert alert-danger">{galat}</div>}

      {k.darurat && (
        <div className="alert alert-danger">
          <strong>Segera cari pertolongan medis: hubungi 119 atau datang ke IGD terdekat.</strong>
          {k.tanda_bahaya.length > 0 && <div>Tanda bahaya: {k.tanda_bahaya.join('; ')}.</div>}
        </div>
      )}
      {k.status === 'diverifikasi' && (
        <div className="alert alert-success">
          <strong>Diagnosis dokter: {k.diagnosis_dokter} (ICD-10 {k.icd10_dokter})</strong>
          <div>Diverifikasi {k.nama_verifikator && `oleh ${k.nama_verifikator} `}pada {tanggal(k.waktu_verifikasi)}.</div>
          {k.catatan && <div>Catatan: {k.catatan}</div>}
        </div>
      )}

      <h2>Dugaan awal sistem</h2>
      {k.hasil.map((h) => (
        <article className="kartu mb-3" key={h.kode}>
          <h3 className="h5">{h.nama}</h3>
          <p className="mb-1"><strong>Usulan kode ICD-10: {h.icd10}</strong> ({h.nama_icd10})</p>
          <p className="mb-1">{h.keterangan}</p>
          <p className="mb-1"><strong>Saran:</strong> {h.saran}</p>
          <small>Berdasarkan aturan {h.aturan.join(', ')}</small>
        </article>
      ))}
      {k.hasil.length === 0 && (
        <div className="alert alert-warning">
          Tidak ada aturan yang cocok dengan gejala ini. <strong>Ini bukan berarti sehat.</strong> Periksakan diri ke
          dokter jika keluhan berlanjut.
        </div>
      )}
      <p><em>Hasil ini adalah dugaan awal, bukan diagnosis. Diagnosis dan kode final ditetapkan dokter.</em></p>
      {k.belum_divalidasi && (
        <p className="alert alert-secondary">
          Sebagian aturan yang dipakai belum divalidasi pakar. Hasil hanya untuk pengembangan dan pengujian.
        </p>
      )}

      <h2>Gejala yang dipilih</h2>
      <ul>{k.gejala.map((g) => <li key={g.kode}>{g.nama} ({g.kode})</li>)}</ul>

      <h2>Penelusuran forward chaining</h2>
      <div className="table-responsive">
        <table className="table table-bordered bg-white">
          <thead><tr><th>Iterasi</th><th>Aturan</th><th>Jika (IF)</th><th>Maka (THEN)</th></tr></thead>
          <tbody>
            {k.jejak.map((j) => (
              <tr key={j.aturan}>
                <td>{j.iterasi}</td>
                <td>{j.aturan}</td>
                <td>{j.premis.map((p, i) => <Fragment key={p.kode}>{i > 0 && <strong> DAN </strong>}{p.nama} ({p.kode})</Fragment>)}</td>
                <td>{j.kesimpulan.nama} ({j.kesimpulan.kode})</td>
              </tr>
            ))}
            {k.jejak.length === 0 && <tr><td colSpan={4}>Tidak ada aturan yang dijalankan.</td></tr>}
          </tbody>
        </table>
      </div>

      {akun.peran === 'dokter' ? (
        <div className="sempit">
          <h2>Verifikasi dokter</h2>
          <Formulir key={k.waktu_verifikasi} kolom={KOLOM_VERIFIKASI} awal={awal} tombol="Simpan verifikasi"
            onKirim={async (isi) => { setData(await api(`konsultasi/${id}/verifikasi/`, 'POST', isi)); window.scrollTo(0, 0) }} />
        </div>
      ) : (
        <button className="btn btn-outline-danger" onClick={hapus}>Hapus data konsultasi ini</button>
      )}
    </>
  )
}
