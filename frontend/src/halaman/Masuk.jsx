import { Link, useLocation } from 'react-router-dom'

import { useAkun } from '../akun.jsx'
import { api } from '../api.js'
import Formulir from '../komponen/Formulir.jsx'

const KOLOM = [
  { nama: 'username', label: 'Nama pengguna' },
  { nama: 'password', label: 'Kata sandi', tipe: 'password' },
]

export default function Masuk() {
  const { setAkun } = useAkun()
  const pesan = useLocation().state?.pesan
  return (
    <div className="kecil mx-auto">
      <h1>Masuk</h1>
      {pesan && <div className="alert alert-success" role="status">{pesan}</div>}
      <Formulir kolom={KOLOM} tombol="Masuk" onKirim={async (isi) => setAkun((await api('masuk/', 'POST', isi)).akun)} />
      <p className="mt-3">Belum punya akun? <Link to="/daftar">Daftar di sini</Link>.</p>
    </div>
  )
}
