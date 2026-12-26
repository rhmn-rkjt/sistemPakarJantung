import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'

import { api } from '../api.js'
import Darurat from '../komponen/Darurat.jsx'
import { useData } from '../useData.js'

export default function Diagnosis() {
  const { data: gejala, galat, setGalat } = useData('gejala/')
  const [dipilih, setDipilih] = useState([])
  const [setuju, setSetuju] = useState(false)
  const [sibuk, setSibuk] = useState(false)
  const pindah = useNavigate()

  const ubah = (kode) =>
    setDipilih((lama) => (lama.includes(kode) ? lama.filter((k) => k !== kode) : [...lama, kode]))

  async function kirim(e) {
    e.preventDefault()
    if (!dipilih.length) return setGalat('Pilih minimal satu gejala.')
    setSibuk(true)
    try {
      const k = await api('konsultasi/', 'POST', { gejala: dipilih, persetujuan: setuju })
      pindah(`/konsultasi/${k.id}`)
    } catch (g) {
      setGalat(g.message)
      setSibuk(false)
    }
  }

  return (
    <form className="sempit" onSubmit={kirim}>
      <h1>Diagnosis awal penyakit jantung</h1>
      <Darurat />
      <fieldset>
        <legend>Pilih semua gejala yang Anda rasakan</legend>
        {gejala?.map((g) => (
          <label key={g.kode} className="kartu d-flex gap-2 py-2 mb-2">
            <input type="checkbox" value={g.kode} checked={dipilih.includes(g.kode)} onChange={() => ubah(g.kode)} />
            <span>{g.nama} <span className="text-secondary">({g.kode})</span></span>
          </label>
        ))}
      </fieldset>
      <div className="kartu my-4">
        <h2 className="mt-0">Persetujuan pemrosesan data kesehatan</h2>
        <p>
          Gejala dan hasil dugaan Anda disimpan untuk ditampilkan kepada Anda dan diverifikasi dokter terdaftar di kota
          Anda. Anda dapat menghapusnya kapan saja. <Link to="/privasi">Baca pemberitahuan privasi</Link>.
        </p>
        <label className="d-flex gap-2">
          <input type="checkbox" name="persetujuan" required checked={setuju} onChange={(e) => setSetuju(e.target.checked)} />
          Saya menyetujui data kesehatan saya diproses untuk tujuan tersebut.
        </label>
      </div>
      {galat && <div className="alert alert-danger" role="alert">{galat}</div>}
      <button className="btn btn-primary" disabled={sibuk || !gejala}>{sibuk ? 'Memproses...' : 'Proses diagnosis'}</button>
    </form>
  )
}
