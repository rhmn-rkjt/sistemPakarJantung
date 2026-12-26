import { Link } from 'react-router-dom'

import { useAkun } from '../akun.jsx'
import { tanggal } from '../format.js'
import Tabel from '../komponen/Tabel.jsx'
import { useData } from '../useData.js'

export default function RiwayatKonsultasi() {
  const dokter = useAkun().akun.peran === 'dokter'
  const { data, galat } = useData('konsultasi/')
  const dugaan = (k) => k.hasil.map((h) => `${h.nama} (${h.icd10})`).join(', ') || 'Tidak ada aturan yang cocok'
  const kolom = [
    { judul: 'Tanggal', isi: (k) => tanggal(k.dibuat) },
    ...(dokter ? [{ judul: 'Pasien', isi: (k) => k.nama_pasien }] : []),
    {
      judul: 'Dugaan sistem', cari: dugaan,
      isi: (k) => <>{dugaan(k)} {k.darurat && <span className="badge text-bg-danger">Darurat</span>}</>,
    },
    { judul: 'Diagnosis dokter', isi: (k) => (k.icd10_dokter ? `${k.diagnosis_dokter} (${k.icd10_dokter})` : '-') },
    { judul: 'Status', isi: (k) => k.status_teks },
  ]
  return (
    <>
      <h1>{dokter ? 'Verifikasi konsultasi' : 'Riwayat konsultasi'}</h1>
      {galat && <div className="alert alert-danger">{galat}</div>}
      {data && <Tabel kolom={kolom} data={data} tindakan={(k) => <Link to={`/konsultasi/${k.id}`}>Buka</Link>} />}
    </>
  )
}
