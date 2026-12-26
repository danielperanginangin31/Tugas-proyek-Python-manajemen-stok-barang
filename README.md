📦 Aplikasi Manajemen Stok Barang

Aplikasi Manajemen Stok Barang merupakan proyek berbasis web yang dikembangkan menggunakan bahasa pemrograman Python, framework Flask, dan database SQLite.

Aplikasi ini dibuat untuk mempermudah proses pengelolaan data barang, mulai dari pencatatan barang, pemantauan jumlah stok, pengelolaan harga, hingga ekspor data.

📋 Deskripsi Proyek

Proyek ini merupakan aplikasi pengelolaan inventaris barang yang dapat dijalankan secara lokal melalui browser. Aplikasi menggunakan database SQLite untuk menyimpan data secara permanen dalam file database.

✨ Fitur Aplikasi

- Menampilkan data barang.
- Menambahkan data barang baru.
- Mengubah data barang.
- Menghapus data barang.
- Mencari barang berdasarkan kode, nama, atau kategori.
- Memfilter barang berdasarkan kategori.
- Mengelola jumlah stok dan harga barang.
- Mengekspor data barang ke format CSV dan JSON.
- Validasi kode barang agar tidak duplikat.
- Validasi stok dan harga agar tidak bernilai negatif.

🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Flask | Backend dan pengelolaan API |
| SQLite | Penyimpanan database |
| HTML | Tampilan antarmuka aplikasi |
| CSV | Format ekspor data |
| JSON | Format pertukaran dan ekspor data |

📁 Struktur Folder

```text
Stok Barang/
├── APK.bat
├── app.py
├── index.html
├── barang.db
├── tugas.db
└── requirements.txt
```

Keterangan File

- `APK.bat` — Menjalankan aplikasi secara otomatis di Windows.
- `app.py` — Backend aplikasi dan pengelolaan API.
- `index.html` — Halaman antarmuka aplikasi.
- `barang.db` — Database utama aplikasi.
- `tugas.db` — File database tambahan yang tidak digunakan oleh backend utama.
- `requirements.txt` — Daftar dependensi Python.

🗄️ Database

Aplikasi menggunakan SQLite dengan nama database utama `barang.db`.

Struktur Tabel `barang`

| Field | Tipe Data | Keterangan |
|---|---|---|
| id | INTEGER | Primary key, auto increment |
| kode | TEXT | Kode unik barang |
| nama | TEXT | Nama barang |
| kategori | TEXT | Kategori barang |
| stok | INTEGER | Jumlah stok barang |
| harga | REAL | Harga barang |

Database akan diinisialisasi secara otomatis saat aplikasi dijalankan apabila tabel belum tersedia. Tidak diperlukan instalasi MySQL atau konfigurasi phpMyAdmin.

💻 Persyaratan Sistem

- Windows
- Python 3
- Flask
- Web browser (Google Chrome, Microsoft Edge, atau lainnya)
- Koneksi internet untuk instalasi dependensi pertama kali.

🚀 Cara Menjalankan Aplikasi

Metode 1 — Menggunakan APK.bat (Direkomendasikan)

1. Download repository melalui tombol **Code → Download ZIP**.
2. Extract file ZIP.
3. Pastikan Python sudah terinstal dan tersedia di PATH Windows.
4. Buka folder `Stok Barang`.
5. Klik dua kali file `APK.bat`.
6. Tunggu proses instalasi Flask dan menjalankan server.
7. Browser akan terbuka secara otomatis.

Jika browser tidak terbuka otomatis, akses:

http://127.0.0.1:5000

Jangan tutup jendela CMD selama aplikasi digunakan.

Metode 2 — Menggunakan CMD

Buka CMD pada folder `Stok Barang`, kemudian jalankan:

```bash
python -m pip install -r requirements.txt
```

Setelah instalasi selesai, jalankan:

```bash
python app.py
```

Buka browser dan akses:

http://127.0.0.1:5000

🔌 API Endpoint

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/barang` | Menampilkan data barang |
| POST | `/api/barang` | Menambahkan barang |
| PUT | `/api/barang/<id>` | Mengubah barang |
| DELETE | `/api/barang/<id>` | Menghapus barang |
| GET | `/api/export/csv` | Mengekspor data CSV |
| GET | `/api/export/json` | Mengekspor data JSON |

🎯 Tujuan Proyek

- Menerapkan bahasa pemrograman Python dalam pengembangan aplikasi.
- Memahami penggunaan framework Flask.
- Menerapkan konsep database SQLite.
- Mengimplementasikan operasi CRUD (Create, Read, Update, Delete).
- Mengembangkan aplikasi pengelolaan stok barang berbasis web.

👨‍💻 Identitas Pengembang

- Nama: Daniel Perangin Angin
- NIM: 202543500181
- Kelas: R3D
- Mata Kuliah: Pemrograman Python
- Dosen Pengampu: Achmad Fauzi M.Kom.

## 📌 Catatan

Projeck ini dibuat untuk pembelajaran dan pengumpulan tugas perkuliahan.

Python · Flask · SQLite | Manajemen Stok Barang
