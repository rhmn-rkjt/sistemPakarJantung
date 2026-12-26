import { useId, useState } from 'react'

/**
 * Formulir umum. kolom: [{ nama, label, tipe, pilihan, wajib, bantuan, terkunci }]
 * tipe: text (bawaan), email, password, date, textarea, select, multi, checkbox
 */
export default function Formulir({ kolom, awal = {}, tombol = 'Simpan', onKirim, onBatal }) {
  const id = useId()
  const [isi, setIsi] = useState(() =>
    Object.fromEntries(kolom.map((k) => [k.nama, awal[k.nama] ?? nilaiKosong(k)])))
  const [galat, setGalat] = useState(null)
  const [sibuk, setSibuk] = useState(false)

  async function kirim(e) {
    e.preventDefault()
    setSibuk(true)
    setGalat(null)
    try {
      await onKirim(isi)
    } catch (g) {
      setGalat(g)
    } finally {
      setSibuk(false)
    }
  }

  return (
    <form className="kartu" onSubmit={kirim}>
      {galat && <div className="alert alert-danger" role="alert">{galat.message}</div>}
      {kolom.map((k) => {
        const pesan = galat?.kolom?.[k.nama]
        const atribut = {
          id: `${id}-${k.nama}`,
          disabled: k.terkunci,
          required: k.wajib !== false && k.tipe !== 'checkbox',
          'aria-invalid': pesan ? true : undefined,
        }
        const ubah = (nilai) => setIsi((lama) => ({ ...lama, [k.nama]: nilai }))
        return (
          <div className={`mb-3 ${k.tipe === 'checkbox' ? 'form-check' : ''}`} key={k.nama}>
            {k.tipe === 'checkbox' && (
              <input {...atribut} type="checkbox" className="form-check-input" checked={isi[k.nama]}
                onChange={(e) => ubah(e.target.checked)} />
            )}
            <label className={k.tipe === 'checkbox' ? 'form-check-label' : 'form-label'} htmlFor={atribut.id}>
              {k.label}{k.wajib === false && k.tipe !== 'checkbox' && ' (opsional)'}
            </label>
            {k.tipe !== 'checkbox' && <Isian k={k} atribut={atribut} nilai={isi[k.nama]} ubah={ubah} />}
            {k.bantuan && <div className="form-text">{k.bantuan}</div>}
            {pesan && <div className="text-danger small">{[pesan].flat().join(' ')}</div>}
          </div>
        )
      })}
      <button className="btn btn-primary" disabled={sibuk}>{sibuk ? 'Memproses...' : tombol}</button>
      {onBatal && <button type="button" className="btn btn-link" onClick={onBatal}>Batal</button>}
    </form>
  )
}

function nilaiKosong(k) {
  if (k.tipe === 'checkbox') return false
  if (k.tipe === 'multi') return []
  return ''
}

function Isian({ k, atribut, nilai, ubah }) {
  if (k.tipe === 'textarea') {
    return <textarea {...atribut} className="form-control" rows={3} value={nilai} onChange={(e) => ubah(e.target.value)} />
  }
  if (k.tipe === 'select') {
    return (
      <select {...atribut} className="form-select" value={nilai} onChange={(e) => ubah(e.target.value)}>
        <option value="" disabled>Pilih...</option>
        {k.pilihan.map(([v, teks]) => <option key={v} value={v}>{teks}</option>)}
      </select>
    )
  }
  if (k.tipe === 'multi') {
    return (
      <select {...atribut} multiple size={8} className="form-select" value={nilai}
        onChange={(e) => ubah([...e.target.selectedOptions].map((o) => o.value))}>
        {k.pilihan.map(([v, teks]) => <option key={v} value={v}>{teks}</option>)}
      </select>
    )
  }
  return <input {...atribut} type={k.tipe ?? 'text'} className="form-control" value={nilai} onChange={(e) => ubah(e.target.value)} />
}
