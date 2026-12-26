# Sistem Pakar Diagnosis Penyakit Jantung

Diagnosis awal penyakit jantung dengan metode forward chaining dan kode ICD-10.

| Folder | Isi |
|---|---|
| `backend` | API: Python, Django 5.2, Django REST Framework |
| `frontend` | Tampilan: React 19, Vite, Bootstrap 5 |
| `database` | Backup database MySQL |

> Aturan medis bawaan adalah rancangan dan **belum divalidasi pakar**. Jangan dipakai untuk pasien sungguhan.

## Kebutuhan

- Python 3.10 atau lebih baru
- Node.js 22 LTS (minimal 22.12)
- MySQL 8.0.16+ atau MariaDB 10.4+ (XAMPP atau Laragon)
- Internet saat pemasangan pertama

## 1. Database

1. Nyalakan **Apache** dan **MySQL** di XAMPP, lalu buka http://localhost/phpmyadmin.
2. Di halaman utama, buka tab **Impor**, pilih `database/pakar_jantung.sql`, lalu klik **Impor**.

Database `pakar_jantung` dibuat otomatis oleh berkas itu.

Pengaturan bawaan: pengguna `root` tanpa kata sandi, port 3306. Jika berbeda, salin `backend/.env.example`
menjadi `backend/.env`, lalu ubah isinya.

## 2. Backend (terminal pertama)

```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

Di macOS/Linux, aktifkan dengan `source venv/bin/activate`.

## 3. Frontend (terminal kedua)

```
cd frontend
npm install
npm run dev
```

Buka **http://localhost:5173**. Biarkan kedua terminal terbuka. Untuk berikutnya, cukup nyalakan MySQL,
aktifkan venv dan jalankan `python manage.py runserver`, lalu `npm run dev`.

Jika PowerShell menolak `activate` atau `npm`, pakai Command Prompt.

## Akun contoh

| Peran | Nama pengguna | Kata sandi |
|---|---|---|
| Admin | admin | adminadmin |
| Dokter | dokter | dokterdokter |
| Pasien | pasien | pasienpasien |

Hanya untuk komputer sendiri. Ganti kata sandinya sebelum website dipakai orang lain.

## Struktur kode

```
backend/
  config/            pengaturan, alamat URL, koneksi MySQL
  akun/              akun, profil pasien dan dokter, hak akses, masukan
  pakar/
    mesin.py         mesin inferensi forward chaining
    layanan.py       menghubungkan database dengan mesin inferensi
    models.py        fakta, penyakit, aturan, konsultasi
    views.py         API
    tests.py         pengujian (python manage.py test)
frontend/src/
  App.jsx            daftar halaman
  api.js             komunikasi dengan backend
  akun.jsx           data akun yang sedang masuk
  komponen/          bagian yang dipakai berulang
  halaman/           satu berkas untuk setiap halaman
```

## Referensi

Gagasan awal: [Heart-Disease-Prediction-System](https://github.com/Kumar-laxmi/Heart-Disease-Prediction-System).
Proyek ini ditulis ulang dengan metode, struktur, dan tampilan yang berbeda.
