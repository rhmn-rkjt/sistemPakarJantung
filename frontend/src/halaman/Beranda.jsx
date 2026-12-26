import { Link } from 'react-router-dom'

import { useAkun } from '../akun.jsx'
import Darurat from '../komponen/Darurat.jsx'

export default function Beranda() {
  const { akun } = useAkun()
  return (
    <div className="sempit">
      <h1>{akun ? `Selamat datang, ${akun.nama}` : 'Kenali dugaan awal penyakit jantung dari gejala Anda'}</h1>
      {akun?.peran === 'dokter' ? (
        <>
          <p>Periksa hasil konsultasi pasien di kota {akun.profil.kota}, lalu tetapkan diagnosis dan kode ICD-10.</p>
          <Link className="btn btn-primary" to="/konsultasi">Buka daftar konsultasi</Link>
        </>
      ) : (
        <>
          <p>
            Pilih gejala yang Anda rasakan. Sistem menelusuri aturan dengan metode forward chaining (runut maju),
            lalu menampilkan dugaan penyakit beserta kode ICD-10 untuk diverifikasi dokter.
          </p>
          <div className="d-flex gap-2 mb-4">
            <Link className="btn btn-primary" to={akun ? '/diagnosis' : '/daftar'}>{akun ? 'Mulai diagnosis' : 'Daftar'}</Link>
            <Link className="btn btn-outline-secondary" to={akun ? '/konsultasi' : '/masuk'}>{akun ? 'Lihat riwayat' : 'Masuk'}</Link>
          </div>
          <Darurat />
        </>
      )}
    </div>
  )
}
