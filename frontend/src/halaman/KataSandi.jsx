import { useState } from 'react'

import { api } from '../api.js'
import Formulir from '../komponen/Formulir.jsx'

const KOLOM = [
  { nama: 'lama', label: 'Kata sandi lama', tipe: 'password' },
  { nama: 'baru', label: 'Kata sandi baru', tipe: 'password', bantuan: 'Minimal 8 karakter dan tidak umum dipakai.' },
]

export default function KataSandi() {
  const [selesai, setSelesai] = useState(0)
  return (
    <div className="kecil">
      <h1>Ubah kata sandi</h1>
      {selesai > 0 && <div className="alert alert-success" role="status">Kata sandi berhasil diubah.</div>}
      <Formulir key={selesai} kolom={KOLOM}
        onKirim={async (isi) => { await api('kata-sandi/', 'POST', isi); setSelesai((n) => n + 1) }} />
    </div>
  )
}
