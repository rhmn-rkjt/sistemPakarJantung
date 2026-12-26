import 'bootstrap/dist/css/bootstrap.min.css'
import './gaya.css'

import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'

import { PenyediaAkun } from './akun.jsx'
import App from './App.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <BrowserRouter>
      <PenyediaAkun>
        <App />
      </PenyediaAkun>
    </BrowserRouter>
  </StrictMode>,
)
