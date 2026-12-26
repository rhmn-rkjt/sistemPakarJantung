import { Link } from 'react-router-dom'

import { useData } from '../useData.js'

export default function DasborAdmin() {
  const { data: d, galat } = useData('ringkasan/')
  if (!d) return galat ? <div className="alert alert-danger">{galat}</div> : <p>Memuat...</p>
  return (
    <>
      <h1>Dasbor admin</h1>
      <div className="row g-3">
        {[
          [d.dokter, `Dokter (${d.dokter_menunggu} menunggu persetujuan)`],
          [d.pasien, 'Pasien'],
          [d.konsultasi, 'Konsultasi'],
          [d.masukan, 'Masukan'],
        ].map(([angka, teks]) => (
          <div className="col-sm-6 col-lg-3" key={teks}><div className="kartu h-100"><span className="angka">{angka}</span>{teks}</div></div>
        ))}
      </div>
      <h2>Basis pengetahuan</h2>
      <p>{d.aturan_valid} dari {d.aturan} aturan sudah divalidasi pakar.</p>
      <Link className="btn btn-primary" to="/kelola/pengetahuan">Kelola basis pengetahuan</Link>
    </>
  )
}
