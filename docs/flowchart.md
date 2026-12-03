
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
    B --> C[Memuat Data dan Konfigurasi]
    C --> D[Membuka Aplikasi Tkinter]
    D --> E[Dashboard]

    E --> F{Pilih Fitur}

    subgraph S1["PEMBELAJARAN"]
        direction LR
        G[Materi Pembelajaran]
        H[Latihan dan Kuis]
    end

    subgraph S2["PEMANTAUAN HASIL BELAJAR"]
        direction LR
        I[Statistik dan Riwayat Nilai]
        J[Grafik Perkembangan]
        K[Ringkasan Progres Belajar]
    end

    F --> G
    F --> H
    F --> I
    F --> J
    F --> K

    G --> L[Kembali ke Dashboard]
    H --> L
    I --> L
    J --> L
    K --> L

    L --> E
    E --> M{Keluar Aplikasi?}
    M -->|Ya| N([Selesai])
    M -->|Tidak| F
```

## 2. Flowchart Proses Pengerjaan Kuis

```mermaid
flowchart TD
    A([Mulai Kuis]) --> B[Memilih Tingkat Kesulitan]
    B --> C[Menampilkan Soal Kuis]
    C --> D[Membaca dan Mengerjakan Soal]
    D --> E{Semua Soal Selesai?}
    E -->|Belum| D
    E -->|Ya| F[Menghitung Nilai]
    F --> G[Menyimpan Riwayat Nilai]
    G --> H[Menampilkan Hasil Kuis]
    H --> I[Menampilkan Pembahasan]
    I --> J([Selesai])
```
