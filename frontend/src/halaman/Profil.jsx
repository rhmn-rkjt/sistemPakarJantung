import { useState } from 'react'

import { useAkun } from '../akun.jsx'
import { api } from '../api.js'
import Formulir from '../komponen/Formulir.jsx'
import { DATA_DIRI } from '../kolom.js'

export default function Profil() {
  const { akun, setAkun } = useAkun()
  const [pesan, setPesan] = useState('')
  const dokter = akun.peran === 'dokter'
  const kolom = [
    ...DATA_DIRI.map((k) =>
      k.nama === 'kota' && dokter ? { ...k, terkunci: true, bantuan: 'Kota dokter hanya dapat diubah admin.' } : k),
    ...(dokter ? [{ nama: 'spesialisasi', label: 'Spesialisasi' }] : []),
  ]
  return (
    <div className="sempit">
      <h1>Profil</h1>
      {pesan && <div className="alert alert-success" role="status">{pesan}</div>}
      <Formulir kolom={kolom} awal={akun.profil}
        onKirim={async (isi) => { setPesan(''); setAkun((await api('saya/', 'PATCH', isi)).akun); setPesan('Profil berhasil diperbarui.') }} />
    </div>
  )
}
