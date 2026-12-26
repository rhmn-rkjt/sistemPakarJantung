export const DATA_DIRI = [
  { nama: 'nama_depan', label: 'Nama depan' },
  { nama: 'nama_belakang', label: 'Nama belakang', wajib: false },
  { nama: 'email', label: 'Email', tipe: 'email' },
  { nama: 'kontak', label: 'Nomor kontak' },
  { nama: 'kota', label: 'Kota', bantuan: 'Dokter hanya melihat konsultasi pasien dengan nama kota yang sama.' },
]

export const KATA_SANDI_BARU = [
  { nama: 'username', label: 'Nama pengguna' },
  {
    nama: 'password', label: 'Kata sandi', tipe: 'password',
    bantuan: 'Minimal 8 karakter, bukan angka semua, dan tidak umum dipakai.',
  },
]
