# AI LOG
## Proyek MPI Pemrograman Dasar Python

### 1. Informasi Proyek
- **Nama Proyek:** MPI Pemrograman Dasar Python
- **Jenis Aplikasi:** Media Pembelajaran Interaktif
- **Bahasa Pemrograman:** Python
- **Library GUI:** Tkinter

### 2. Penggunaan AI

AI digunakan sebagai alat bantu selama proses pengembangan aplikasi. Bantuan AI meliputi:

1. **Perencanaan Aplikasi**  
   Membantu menyusun ide, menentukan fitur, dan merancang struktur aplikasi MPI Pemrograman Dasar Python.

2. **Pengembangan Fitur**  
   Membantu memberikan referensi kode Python untuk fitur materi pembelajaran, latihan dan kuis, statistik nilai, grafik perkembangan, serta ringkasan progres belajar.

3. **Perbaikan dan Debugging**  
   Membantu memahami pesan kesalahan, mencari penyebab masalah, dan memberikan alternatif perbaikan kode.

4. **Pengembangan Tampilan**  
   Membantu menyusun tampilan dashboard dan halaman aplikasi agar lebih rapi dan mudah digunakan.

5. **Dokumentasi Proyek**  
   Membantu menyusun README, panduan penggunaan, dokumentasi fitur, pengujian aplikasi, dan flowchart.

### 3. Cara Penggunaan AI

- Memberikan pertanyaan atau instruksi sesuai kebutuhan pengembangan.
- Meminta penjelasan kode dengan bahasa yang mudah dipahami.
- Menggunakan saran AI sebagai referensi, bukan langsung menganggap semua hasilnya benar.
- Memeriksa dan mencoba kode pada aplikasi.
- Memperbaiki bagian yang masih mengalami kendala.

### 4. Contoh Penggunaan AI

**AI yang digunakan:** ChatGPT

**Contoh prompt:**

"Bantu saya mengembangkan aplikasi Media Pembelajaran Interaktif Pemrograman Dasar Python menggunakan Python dan Tkinter. Saya ingin menambahkan fitur statistik nilai kuis yang dapat menampilkan jumlah percobaan, nilai tertinggi, rata-rata nilai, dan jumlah jawaban benar."

**Bantuan yang diberikan AI:**
- Memberikan referensi kode untuk mengolah data riwayat nilai kuis.
- Membantu menyusun fungsi untuk menghitung statistik nilai.
- Memberikan penjelasan mengenai penerapan kode pada aplikasi Tkinter.

**Perubahan yang dilakukan pengembang:**
- Menyesuaikan kode dengan struktur aplikasi yang sudah dibuat.
- Menguji fitur statistik menggunakan data riwayat nilai.
- Memperbaiki bagian yang belum sesuai dengan kebutuhan aplikasi.

**Hasil:** Fitur statistik nilai berhasil dikembangkan dan digunakan untuk menampilkan ringkasan hasil kuis.

## 5. Penggunaan AI dalam Proses Debugging

AI digunakan sebagai alat bantu untuk mengidentifikasi penyebab masalah, memahami pesan error, dan menentukan langkah perbaikan pada aplikasi MPI.

### Kasus 1 – Penyesuaian Jumlah Soal dan Sistem Kuis Berdasarkan Materi

**Kendala:**
Pengembangan sistem kuis berdasarkan materi membutuhkan penyesuaian jumlah soal agar perhitungan nilai, tampilan nomor soal, dan penyimpanan riwayat mengikuti jumlah soal yang digunakan.

**Bantuan AI:**
AI membantu menjelaskan penyesuaian kode dan memeriksa perubahan pada sistem kuis.

**Hasil:**
Sistem kuis menggunakan jumlah soal aktif dalam perhitungan nilai dan proses pengerjaan.

### Kasus 2 – Memperbaiki NameError pada Kuis

**Pesan error:**
`NameError: name 'daftar_tombol_materi' is not defined`

**Penyebab:**
Terdapat kode pemeriksaan sementara yang menggunakan variabel `daftar_tombol_materi` di dalam fungsi `tampilkan_soal()`, padahal variabel tersebut tidak tersedia di fungsi tersebut.

**Bantuan AI:**
AI membantu memeriksa pesan error, menunjukkan lokasi kesalahan pada baris 769 di `main.py`, dan menjelaskan penyebabnya.

**Perbaikan oleh pengembang:**
Menghapus satu baris kode pemeriksaan yang salah penempatan tanpa mengubah fungsi utama kuis.

**Hasil:**
Setelah diperbaiki, kuis dapat dilanjutkan hingga nilai ditampilkan tanpa munculnya NameError.

### 6. Peran Pengembang

Pengembang tetap bertanggung jawab dalam menentukan fitur, memahami kode, menerapkan perubahan, menjalankan pengujian, memperbaiki aplikasi, dan mengelola proyek melalui GitHub.

### 7. Kesimpulan

AI membantu proses pengembangan MPI Pemrograman Dasar Python, terutama dalam memahami pemrograman, mencari solusi kesalahan, mengembangkan fitur, dan menyusun dokumentasi. Seluruh hasil bantuan AI perlu diperiksa dan diuji kembali agar sesuai dengan kebutuhan aplikasi.