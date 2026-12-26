import { Link, NavLink, Outlet, useNavigate } from 'react-router-dom'

import { useAkun } from '../akun.jsx'
import { api } from '../api.js'

const MENU = {
  tamu: [['/', 'Beranda'], ['/daftar', 'Daftar'], ['/masuk', 'Masuk']],
  pasien: [['/', 'Beranda'], ['/diagnosis', 'Diagnosis'], ['/konsultasi', 'Riwayat'], ['/profil', 'Profil'], ['/masukan', 'Masukan']],
  dokter: [['/', 'Beranda'], ['/konsultasi', 'Verifikasi'], ['/profil', 'Profil'], ['/masukan', 'Masukan']],
  admin: [['/', 'Dasbor'], ['/kelola/dokter', 'Dokter'], ['/kelola/pasien', 'Pasien'], ['/kelola/pengetahuan', 'Basis Pengetahuan'], ['/kelola/masukan', 'Masukan']],
}

export default function Kerangka() {
  const { akun, setAkun } = useAkun()
  const pindah = useNavigate()

  async function keluar() {
    try {
      await api('keluar/', 'POST')
    } catch (e) {
      if (e.status !== 403) return window.alert(e.message) // 403 berarti sesi memang sudah berakhir
    }
    setAkun(null)
    pindah('/')
  }

  return (
    <>
      <header className="kepala">
        <div className="container d-flex flex-wrap align-items-center justify-content-between gap-2 py-2">
          <Link className="merek" to="/">Sistem Pakar Jantung</Link>
          <nav className="nav" aria-label="Menu utama">
            {MENU[akun?.peran ?? 'tamu'].map(([ke, teks]) => (
              <NavLink key={ke} className="nav-link" to={ke} end={ke === '/'}>{teks}</NavLink>
            ))}
            {akun && <NavLink className="nav-link" to="/kata-sandi">Kata Sandi</NavLink>}
            {akun && <button className="nav-link" onClick={keluar}>Keluar ({akun.username})</button>}
          </nav>
        </div>
      </header>
      <main className="container py-4"><Outlet /></main>
      <footer className="kaki py-3">
        <div className="container">
          Hasil sistem adalah dugaan awal, bukan diagnosis dokter. Keadaan darurat: hubungi 119.{' '}
          <Link to="/privasi">Pemberitahuan privasi</Link>
        </div>
      </footer>
    </>
  )
}
