import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'

import { api } from '../api.js'
import Formulir from '../komponen/Formulir.jsx'
import { DATA_DIRI, KATA_SANDI_BARU } from '../kolom.js'

export default function Daftar() {
  const [peran, setPeran] = useState('pasien')
  const pindah = useNavigate()
  const kolom = [
    ...DATA_DIRI,
    { nama: 'tanggal_lahir', label: 'Tanggal lahir', tipe: 'date' },
    ...(peran === 'dokter' ? [{ nama: 'spesialisasi', label: 'Spesialisasi' }] : []),
    ...KATA_SANDI_BARU,
  ]

  async function kirim(isi) {
    await api('daftar/', 'POST', { ...isi, peran })
    pindah('/masuk', {
      state: {
        pesan: peran === 'dokter'
          ? 'Pendaftaran berhasil. Akun dokter dapat dipakai setelah disetujui admin.'
          : 'Pendaftaran berhasil. Silakan masuk.',
      },
    })
  }

  return (
    <div className="sempit mx-auto">
      <h1>Pendaftaran Akun</h1>
      <div className="btn-group mb-3" role="group" aria-label="Daftar sebagai">
        {[['pasien', 'Pasien'], ['dokter', 'Dokter']].map(([v, teks]) => (
          <button key={v} type="button" aria-pressed={peran === v}
            className={`btn ${peran === v ? 'btn-primary' : 'btn-outline-secondary'}`} onClick={() => setPeran(v)}>{teks}</button>
        ))}
      </div>
      <Formulir key={peran} kolom={kolom} tombol="Daftar" onKirim={kirim} />
      <p className="mt-3">Data Anda dikelola sesuai <Link to="/privasi">pemberitahuan privasi</Link>.</p>
    </div>
  )
}
