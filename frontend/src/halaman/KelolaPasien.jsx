import { api } from '../api.js'
import { tanggal } from '../format.js'
import Tabel from '../komponen/Tabel.jsx'
import { useData } from '../useData.js'

const TABEL = [
  { judul: 'Nama', isi: (p) => p.nama },
  { judul: 'Email', isi: (p) => p.email },
  { judul: 'Kontak', isi: (p) => p.kontak },
  { judul: 'Kota', isi: (p) => p.kota },
  { judul: 'Tanggal lahir', isi: (p) => tanggal(p.tanggal_lahir, false) },
]

export default function KelolaPasien() {
  const { data, galat, setGalat, muat } = useData('pasien/')

  function hapus(p) {
    if (!window.confirm(`Hapus ${p.nama} beserta akun dan seluruh riwayat konsultasinya secara permanen?`)) return
    api(`pasien/${p.id}/`, 'DELETE').then(muat).catch((g) => setGalat(g.message))
  }

  return (
    <>
      <h1>Pasien</h1>
      {galat && <div className="alert alert-danger" role="alert">{galat}</div>}
      {data && <Tabel kolom={TABEL} data={data}
        tindakan={(p) => <button className="btn btn-sm btn-outline-danger" onClick={() => hapus(p)}>Hapus</button>} />}
    </>
  )
}
