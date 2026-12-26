import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// Permintaan ke /api diteruskan ke Django. changeOrigin harus false agar
// pemeriksaan CSRF Django melihat alamat yang sama dengan browser.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: { '/api': { target: 'http://127.0.0.1:8000', changeOrigin: false } },
  },
})
