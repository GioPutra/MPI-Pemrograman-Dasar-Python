
# FLOWCHART PROGRAM
## MPI Pemrograman Dasar Python

Flowchart ini menggambarkan alur utama aplikasi MPI Pemrograman Dasar Python serta proses pengerjaan kuis.

## Tampilan Flowchart

![Flowchart Alur Utama Aplikasi](flowchart-utama.png)

![Flowchart Proses Pengerjaan Kuis](flowchart-kuis.png)

## 1. Flowchart Alur Utama Aplikasi

```mermaid
flowchart TB
    A([Mulai]) --> B[Menjalankan main.py]
    B --> C[Membuka Aplikasi Tkinter]
    C --> D[Menampilkan Dashboard]
    D --> E{Pilih Menu}

    E -->|Materi| F[Materi Pembelajaran]
    F --> G[Menampilkan Daftar Materi]
    G --> H{Mencari Materi?}
    H -->|Ya| I[Memasukkan Kata Kunci]
    I --> J[Menampilkan Materi yang Sesuai]
    H -->|Tidak| K[Memilih Materi]
    J --> K
    K --> L[Mempelajari Materi dan Contoh Kode]
    L --> M[Kembali ke Dashboard]

    E -->|Kuis| N[Latihan dan Kuis]
    E -->|Profil| O[Profil Pengguna]
    E -->|Tentang| P[Tentang Aplikasi]
    E -->|Riwayat| Q[Riwayat Nilai]
    E -->|Statistik| R[Statistik Nilai]
    E -->|Grafik| S[Grafik Perkembangan Nilai]
    E -->|Progres| T[Ringkasan Progres Belajar]

    N --> M
    O --> M
    P --> M
    Q --> M
    R --> M
    S --> M
    T --> M

    M --> D
    E -->|Keluar| U{Konfirmasi Keluar?}
    U -->|Ya| V([Selesai])
    U -->|Tidak| D
```

## 2. Flowchart Proses Pengerjaan Kuis

```mermaid
flowchart TD
    A([Mulai Kuis]) --> B{Jenis Kuis?}

    B -->|Kuis Umum| C[Memilih Tingkat Kesulitan]
    B -->|Latihan Materi| D[Memilih Materi Pembelajaran]

    C --> E[Memilih 10 Soal Secara Acak]
    D --> F[Memilih 10 Soal Sesuai Materi]

    E --> G[Menampilkan Soal dan Pilihan Jawaban]
    F --> G

    G --> H[Memilih Jawaban]
    H --> I{Jawaban Sudah Dipilih?}

    I -->|Belum| H
    I -->|Sudah| J[Memeriksa Jawaban]

    J --> K[Menampilkan Status Jawaban dan Pembahasan]
    K --> L{Masih Ada Soal?}

    L -->|Ya| M[Menampilkan Soal Berikutnya]
    M --> G

    L -->|Tidak| N[Menghitung Nilai Akhir]
    N --> O[Menyimpan Riwayat Nilai]
    O --> P[Menampilkan Hasil Kuis]

    P --> Q{Pilihan Selanjutnya?}
    Q -->|Ulangi Soal Sama| R[Memulai Ulang dengan Soal yang Sama]
    Q -->|Coba Soal Berbeda| S[Memilih 10 Soal Acak Baru]
    Q -->|Kembali ke Menu| T([Kembali ke Dashboard])

    R --> G
    S --> G
```
