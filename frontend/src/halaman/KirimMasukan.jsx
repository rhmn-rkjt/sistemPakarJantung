import { useState } from 'react'

import { api } from '../api.js'
import Formulir from '../komponen/Formulir.jsx'

const KOLOM = [{ nama: 'pesan', label: 'Masukan Anda', tipe: 'textarea' }]

export default function KirimMasukan() {
  const [terkirim, setTerkirim] = useState(0)
  return (
    <div className="sempit">
      <h1>Kirim masukan</h1>
      {terkirim > 0 && <div className="alert alert-success" role="status">Terima kasih, masukan Anda sudah terkirim.</div>}
      <Formulir key={terkirim} kolom={KOLOM} tombol="Kirim"
        onKirim={async (isi) => { await api('masukan/', 'POST', isi); setTerkirim((n) => n + 1) }} />
    </div>
  )
}
