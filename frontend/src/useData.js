import { useCallback, useEffect, useState } from 'react'

import { api } from './api.js'

/** Mengambil data dari API saat komponen tampil; `muat` memuat ulang. */
export function useData(alamat) {
  const [data, setData] = useState(null)
  const [galat, setGalat] = useState('')

  const muat = useCallback(
    () => api(alamat).then((d) => { setData(d); setGalat('') }, (e) => setGalat(e.message)),
    [alamat],
  )

  useEffect(() => {
    muat()
  }, [muat])

  return { data, setData, galat, setGalat, muat }
}
