# Sistem Transaksi Penggilingan Padi

Aplikasi sistem transaksi untuk jasa penggilingan padi di desa yang mencatat berat gabah dan biaya penggilingan.

## Fitur

### Admin
- **CRUD Data Pelanggan (Petani)**: Tambah, lihat, edit, dan hapus data petani
- **Atur Harga Jasa per kg**: Tetapkan harga jasa penggilingan per kilogram
- **Lihat Laporan Penggilingan**: 
  - Laporan harian
  - Laporan bulanan
  - Laporan semua transaksi
  - Statistik keseluruhan

### Operator
- **Input Transaksi Penggilingan**: Input transaksi dengan perhitungan otomatis (kg × tarif/kg)
- **Cari Petani**: Pencarian petani berdasarkan nama atau nomor telepon
- **Lihat Riwayat Transaksi**: 
  - Transaksi hari ini
  - Riwayat transaksi per petani
  - Semua riwayat transaksi

## Instalasi

1. Pastikan Python 3.6 atau lebih baru sudah terinstall
2. Clone atau download repository ini
3. Tidak perlu install dependencies tambahan (menggunakan library built-in Python)

## Cara Menjalankan

```bash
python main.py
```

## Login Default

- **Admin**:
  - Username: `admin`
  - Password: `admin123`

- **Operator**:
  - Username: `operator`
  - Password: `operator123`

## Struktur Database

Aplikasi menggunakan SQLite dengan tabel-tabel berikut:

- `customers`: Data pelanggan (petani)
- `prices`: Harga jasa per kg
- `transactions`: Transaksi penggilingan
- `users`: Data pengguna (admin dan operator)

## Struktur File

- `main.py`: Entry point aplikasi dengan menu login
- `database.py`: Setup dan koneksi database
- `models.py`: Model data
- `admin.py`: Fungsi-fungsi untuk admin
- `operator.py`: Fungsi-fungsi untuk operator
- `utils.py`: Fungsi utilitas

## Catatan

- Database akan dibuat otomatis saat pertama kali menjalankan aplikasi
- Harga default ditetapkan Rp 500/kg
- Semua data disimpan dalam file `penggilingan_padi.db`

