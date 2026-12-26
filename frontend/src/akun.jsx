import { createContext, useContext, useEffect, useState } from 'react'

import { api } from './api.js'

const KonteksAkun = createContext(null)

export const useAkun = () => useContext(KonteksAkun)

export function PenyediaAkun({ children }) {
  const [akun, setAkun] = useState(undefined) // undefined = sedang diperiksa
  const [galat, setGalat] = useState('')

  useEffect(() => {
    api('saya/')
      .then((d) => setAkun(d.akun))
      .catch((e) => setGalat(e.message))
  }, [])

  if (galat) return <div className="container py-5"><div className="alert alert-danger">{galat}</div></div>
  if (akun === undefined) return <p className="container py-5">Memuat...</p>
  return <KonteksAkun.Provider value={{ akun, setAkun }}>{children}</KonteksAkun.Provider>
}
