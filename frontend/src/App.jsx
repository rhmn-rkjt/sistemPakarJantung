import { Navigate, Route, Routes } from 'react-router-dom'

import { useAkun } from './akun.jsx'
import Kerangka from './komponen/Kerangka.jsx'
import Beranda from './halaman/Beranda.jsx'
import Daftar from './halaman/Daftar.jsx'
import DasborAdmin from './halaman/DasborAdmin.jsx'
import Diagnosis from './halaman/Diagnosis.jsx'
import HasilKonsultasi from './halaman/HasilKonsultasi.jsx'
import KataSandi from './halaman/KataSandi.jsx'
import KelolaDokter from './halaman/KelolaDokter.jsx'
import KelolaMasukan from './halaman/KelolaMasukan.jsx'
import KelolaPasien from './halaman/KelolaPasien.jsx'
import KelolaPengetahuan from './halaman/KelolaPengetahuan.jsx'
import KirimMasukan from './halaman/KirimMasukan.jsx'
import Masuk from './halaman/Masuk.jsx'
import Privasi from './halaman/Privasi.jsx'
import Profil from './halaman/Profil.jsx'
import RiwayatKonsultasi from './halaman/RiwayatKonsultasi.jsx'

export default function App() {
  const { akun } = useAkun()
  // Ini hanya mengatur tampilan; hak akses sebenarnya diperiksa backend.
  const khusus = (peran, halaman) => {
    if (!akun) return <Navigate to="/masuk" replace />
    return peran.includes(akun.peran) ? halaman : <Navigate to="/" replace />
  }

  return (
    <Routes>
      <Route element={<Kerangka />}>
        <Route index element={akun?.peran === 'admin' ? <DasborAdmin /> : <Beranda />} />
        <Route path="masuk" element={akun ? <Navigate to="/" replace /> : <Masuk />} />
        <Route path="daftar" element={akun ? <Navigate to="/" replace /> : <Daftar />} />
        <Route path="privasi" element={<Privasi />} />
        <Route path="diagnosis" element={khusus(['pasien'], <Diagnosis />)} />
        <Route path="konsultasi" element={khusus(['pasien', 'dokter'], <RiwayatKonsultasi />)} />
        <Route path="konsultasi/:id" element={khusus(['pasien', 'dokter'], <HasilKonsultasi />)} />
        <Route path="profil" element={khusus(['pasien', 'dokter'], <Profil />)} />
        <Route path="masukan" element={khusus(['pasien', 'dokter'], <KirimMasukan />)} />
        <Route path="kata-sandi" element={khusus(['pasien', 'dokter', 'admin'], <KataSandi />)} />
        <Route path="kelola/dokter" element={khusus(['admin'], <KelolaDokter />)} />
        <Route path="kelola/pasien" element={khusus(['admin'], <KelolaPasien />)} />
        <Route path="kelola/pengetahuan" element={khusus(['admin'], <KelolaPengetahuan />)} />
        <Route path="kelola/masukan" element={khusus(['admin'], <KelolaMasukan />)} />
        <Route path="*" element={<h1>Halaman tidak ditemukan</h1>} />
      </Route>
    </Routes>
  )
}
