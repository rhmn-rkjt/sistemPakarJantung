const BAGIAN = [
  ['Data yang disimpan', 'Nama, nama pengguna, email, kontak, kota, tanggal lahir, gejala yang dipilih, dan hasil dugaan sistem.'],
  ['Tujuan', 'Memberi dugaan awal penyakit jantung dan memungkinkan dokter memverifikasinya. Data tidak dipakai untuk tujuan lain.'],
  ['Siapa yang dapat melihat', 'Hasil konsultasi dapat dilihat Anda dan dokter yang disetujui admin di kota yang sama. Admin mengelola data akun dan basis data.'],
  ['Hak Anda', 'Anda dapat melihat riwayat, memperbaiki profil, dan menarik persetujuan dengan menghapus data konsultasi. Untuk menghapus akun, hubungi pengelola sistem.'],
  ['Penyimpanan', 'Data konsultasi disimpan sampai Anda menghapusnya atau penelitian selesai.'],
]

export default function Privasi() {
  return (
    <div className="sempit">
      <h1>Pemberitahuan privasi</h1>
      <p>Data kesehatan termasuk data pribadi yang bersifat spesifik menurut UU Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi.</p>
      {BAGIAN.map(([judul, isi]) => <section key={judul}><h2>{judul}</h2><p>{isi}</p></section>)}
    </div>
  )
}
