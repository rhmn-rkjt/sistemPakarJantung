import { api } from '../api.js'
import { tanggal } from '../format.js'
import Tabel from '../komponen/Tabel.jsx'
import { useData } from '../useData.js'

const TABEL = [
  { judul: 'Tanggal', isi: (m) => tanggal(m.dibuat) },
  { judul: 'Pengirim', isi: (m) => m.pengirim },
  { judul: 'Pesan', isi: (m) => m.pesan },
]

export default function KelolaMasukan() {
  const { data, galat, setGalat, muat } = useData('masukan/')

  function hapus(m) {
    if (!window.confirm('Hapus masukan ini secara permanen?')) return
    api(`masukan/${m.id}/`, 'DELETE').then(muat).catch((g) => setGalat(g.message))
  }

  return (
    <>
      <h1>Masukan pengguna</h1>
      {galat && <div className="alert alert-danger" role="alert">{galat}</div>}
      {data && <Tabel kolom={TABEL} data={data}
        tindakan={(m) => <button className="btn btn-sm btn-outline-danger" onClick={() => hapus(m)}>Hapus</button>} />}
    </>
  )
}
