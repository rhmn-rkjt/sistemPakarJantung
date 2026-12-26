import { useState } from 'react'

/** Tabel dengan pencarian. kolom: [{ judul, isi: (baris) => tampilan, cari: (baris) => teks }] */
export default function Tabel({ kolom, data, tindakan }) {
  const [kata, setKata] = useState('')
  const cocok = data.filter((b) =>
    kolom.some((k) => String(k.cari ? k.cari(b) : k.isi(b)).toLowerCase().includes(kata.toLowerCase())))

  return (
    <>
      <input type="search" className="form-control kecil mb-3" placeholder="Cari..." aria-label="Cari"
        value={kata} onChange={(e) => setKata(e.target.value)} />
      <div className="table-responsive">
        <table className="table table-bordered bg-white align-middle">
          <thead>
            <tr>{kolom.map((k) => <th key={k.judul}>{k.judul}</th>)}{tindakan && <th>Tindakan</th>}</tr>
          </thead>
          <tbody>
            {cocok.map((b) => (
              <tr key={b.id}>
                {kolom.map((k) => <td key={k.judul}>{k.isi(b)}</td>)}
                {tindakan && <td><div className="d-flex flex-wrap gap-2">{tindakan(b)}</div></td>}
              </tr>
            ))}
            {cocok.length === 0 && (
              <tr><td colSpan={kolom.length + 1}>{data.length ? 'Data tidak ditemukan.' : 'Belum ada data.'}</td></tr>
            )}
          </tbody>
        </table>
      </div>
    </>
  )
}
