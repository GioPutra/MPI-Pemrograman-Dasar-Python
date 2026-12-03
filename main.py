import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import random
import json
import os
import csv
from datetime import datetime
# Konfigurasi aplikasi
JUDUL_APLIKASI = "MPI Pemrograman Dasar Python"
WARNA_BACKGROUND = "#f0f4f8"
WARNA_UTAMA = "#17365D"
JUMLAH_SOAL_KUIS = 10
# Lokasi file untuk menyimpan riwayat nilai
FILE_RIWAYAT_NILAI = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "riwayat_nilai.json"
)

# Lokasi file untuk menyimpan profil pengguna
FILE_PROFIL_PENGGUNA = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "profil_pengguna.json"
)

# Fungsi untuk menyimpan profil pengguna
def simpan_profil_pengguna(nama, kelas, jurusan):
    data_profil = {
        "nama": nama,
        "kelas": kelas,
        "jurusan": jurusan
    }

    try:
        with open(FILE_PROFIL_PENGGUNA, "w", encoding="utf-8") as file:
            json.dump(
                data_profil,
                file,
                indent=4,
                ensure_ascii=False
            )
        return True

    except OSError:
        messagebox.showerror(
            "Profil Pengguna",
            "Profil gagal disimpan."
        )
        return False

# Fungsi untuk membaca profil pengguna
def baca_profil_pengguna():
    if not os.path.exists(FILE_PROFIL_PENGGUNA):
        return None

    try:
        with open(FILE_PROFIL_PENGGUNA, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None
# Fungsi untuk menyimpan riwayat nilai kuis
def simpan_riwayat_nilai(
    tingkat, skor, nilai, total_soal=None, materi=None
):
    riwayat = []

    if os.path.exists(FILE_RIWAYAT_NILAI):
        try:
            with open(FILE_RIWAYAT_NILAI, "r", encoding="utf-8") as file:
                riwayat = json.load(file)
        except (json.JSONDecodeError, OSError):
            riwayat = []

    if total_soal is None:
        total_soal = JUMLAH_SOAL_KUIS

    data_nilai = {
        "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "tingkat": tingkat,
        "materi": materi if materi else "-",
        "skor": skor,
        "total_soal": total_soal,
        "nilai": nilai
    }

    riwayat.append(data_nilai)

    with open(FILE_RIWAYAT_NILAI, "w", encoding="utf-8") as file:
        json.dump(riwayat, file, indent=4, ensure_ascii=False)
# Data materi pembelajaran
DATA_MATERI = [
    {
        "judul": "1. Pengenalan Python",
        "isi": (
            "Python adalah bahasa pemrograman tingkat tinggi "
            "yang mudah dipelajari dan memiliki sintaks sederhana.\n\n"
            "Python dapat digunakan untuk membuat aplikasi desktop, "
            "website, mengolah data, kecerdasan buatan, dan otomatisasi.\n\n"
            "Python dikembangkan oleh Guido van Rossum dan pertama "
            "kali dirilis pada tahun 1991."
        ),
        "contoh": 'print("Halo, Dunia!")'
    },
    {
        "judul": "2. Variabel dalam Python",
        "isi": (
            "Variabel adalah tempat untuk menyimpan data di dalam program.\n\n"
            "Variabel dapat digunakan untuk menyimpan nama, umur, alamat, "
            "dan berbagai informasi lainnya.\n\n"
            "Nama variabel tidak boleh diawali angka dan tidak boleh "
            "menggunakan spasi."
        ),
        "contoh": 'nama = "Gio"\numur = 17\nprint(nama)\nprint(umur)'
    },
    {
        "judul": "3. Tipe Data Python",
        "isi": (
            "Tipe data merupakan jenis nilai yang disimpan dalam variabel.\n\n"
            "Beberapa tipe data dasar Python adalah:\n\n"
            "1. Integer: bilangan bulat.\n"
            "2. Float: bilangan desimal.\n"
            "3. String: kumpulan karakter atau teks.\n"
            "4. Boolean: nilai True atau False."
        ),
        "contoh": (
            'umur = 17\n'
            'tinggi = 165.5\n'
            'nama = "Gio"\n'
            'aktif = True\n\n'
            'print(type(umur))\n'
            'print(type(tinggi))\n'
            'print(type(nama))\n'
            'print(type(aktif))'
        )
    },
    {
        "judul": "4. Operator Dasar Python",
        "isi": (
            "Operator adalah simbol yang digunakan untuk melakukan "
            "operasi terhadap data.\n\n"
            "Operator aritmatika dasar meliputi:\n\n"
            "+ : Penjumlahan\n"
            "- : Pengurangan\n"
            "* : Perkalian\n"
            "/ : Pembagian\n"
            "% : Modulus atau sisa bagi\n"
            "// : Pembagian bulat\n"
            "** : Perpangkatan"
        ),
        "contoh": (
            'angka1 = 10\n'
            'angka2 = 5\n\n'
            'print(angka1 + angka2)\n'
            'print(angka1 - angka2)\n'
            'print(angka1 * angka2)\n'
            'print(angka1 / angka2)'
        )
    }
]


def buat_soal(soal, pilihan, jawaban, pembahasan="", materi=""):
    """Membuat satu data soal beserta pembahasan dan kategori materinya."""
    return {
        "soal": soal,
        "pilihan": pilihan,
        "jawaban": jawaban,
        "pembahasan": pembahasan,
        "materi": materi
    }


# Setiap tingkat memiliki 20 soal. Total tetap 60 soal.
BANK_SOAL = {
    "Mudah": [
        buat_soal(
    "Python termasuk jenis ...",
    ["Bahasa pemrograman", "Perangkat keras", "Sistem operasi", "Jaringan komputer"],
    0,
    "Python adalah bahasa pemrograman, yaitu bahasa yang digunakan untuk memberikan instruksi kepada komputer.",
    "Pengenalan Python"
),
        buat_soal(
    "Siapa pengembang Python?",
    ["Bill Gates", "Guido van Rossum", "Steve Jobs", "Mark Zuckerberg"],
    1,
    "Python dikembangkan oleh Guido van Rossum dan pertama kali dirilis pada tahun 1991.",
    "Pengenalan Python"
),
        buat_soal("Pada tahun berapa Python pertama kali dirilis?", ["1980", "1985", "1991", "2000"], 2, "Python pertama kali dirilis pada tahun 1991."),
        buat_soal("Perintah untuk menampilkan teks adalah ...", ["input()", "show()", "print()", "write()"], 2, "Fungsi print() digunakan untuk menampilkan teks atau nilai ke layar."),
        buat_soal("Variabel digunakan untuk ...", ["Menyimpan data", "Mematikan komputer", "Menghapus aplikasi", "Menggambar"], 0, "Variabel merupakan tempat untuk menyimpan data agar dapat digunakan kembali dalam program."),
        buat_soal("Manakah nama variabel yang benar?", ["2nama", "nama siswa", "nama_siswa", "nama-siswa"], 2, "nama_siswa valid karena tidak diawali angka dan tidak mengandung spasi atau tanda hubung."),
        buat_soal("Tipe data untuk bilangan bulat adalah ...", ["String", "Integer", "Float", "Boolean"], 1, "Integer (int) digunakan untuk menyimpan bilangan bulat, misalnya 17 atau 25."),
        buat_soal("Tipe data untuk teks adalah ...", ["String", "Integer", "Float", "Boolean"], 0, "String (str) digunakan untuk menyimpan teks atau kumpulan karakter."),
        buat_soal("True dan False termasuk tipe data ...", ["String", "Integer", "Boolean", "Float"], 2, "Boolean (bool) memiliki dua nilai, yaitu True dan False."),
        buat_soal("Tipe data untuk angka desimal adalah ...", ["Integer", "String", "Float", "Boolean"], 2, "Float digunakan untuk menyimpan angka yang memiliki bagian desimal, misalnya 3.5."),
        buat_soal("Simbol penjumlahan dalam Python adalah ...", ["+", "-", "*", "/"], 0, "Operator + digunakan untuk melakukan penjumlahan."),
        buat_soal("Simbol pengurangan dalam Python adalah ...", ["+", "-", "*", "/"], 1, "Operator - digunakan untuk melakukan pengurangan."),
        buat_soal("Simbol perkalian dalam Python adalah ...", ["+", "-", "*", "/"], 2, "Operator * digunakan untuk melakukan perkalian."),
        buat_soal("Simbol pembagian dalam Python adalah ...", ["+", "-", "*", "/"], 3, "Operator / digunakan untuk melakukan pembagian dan menghasilkan nilai bertipe float."),
        buat_soal("Apa hasil dari 4 + 3?", ["6", "7", "8", "9"], 1, "4 ditambah 3 sama dengan 7."),
        buat_soal("Apa hasil dari 9 - 5?", ["3", "4", "5", "6"], 1, "9 dikurangi 5 sama dengan 4."),
        buat_soal("Apa hasil dari 3 * 4?", ["7", "10", "12", "14"], 2, "3 dikalikan 4 sama dengan 12."),
        buat_soal('Pada kode nama = "Rina", nilai "Rina" bertipe ...', ["Integer", "Float", "String", "Boolean"], 2, "Nilai Rina ditulis di dalam tanda kutip sehingga merupakan data teks bertipe String."),
        buat_soal("Manakah nilai Boolean?", ['"Benar"', "25", "3.5", "True"], 3, "True merupakan salah satu nilai Boolean. Nilai Boolean lainnya adalah False."),
        buat_soal("Fungsi type() digunakan untuk mengetahui ...", ["Nama file", "Tipe data", "Warna teks", "Ukuran layar"], 1, "Fungsi type() digunakan untuk mengetahui tipe data dari suatu nilai atau variabel.")
    ],
    "Menengah": [
        buat_soal("Apa keluaran dari print(10 + 5)?", ["10", "15", "105", "5"], 1, "Operasi 10 + 5 menghasilkan 15, lalu print() menampilkannya."),
        buat_soal("Apa keluaran dari print(12 - 7)?", ["4", "5", "6", "19"], 1, "12 dikurangi 7 menghasilkan 5."),
        buat_soal("Apa keluaran dari print(6 * 3)?", ["9", "12", "18", "21"], 2, "6 dikalikan 3 menghasilkan 18."),
        buat_soal("Apa hasil dari 20 / 4 di Python?", ["5", "5.0", "16", "80"], 1, "Operator / melakukan pembagian biasa. Di Python, hasil 20 / 4 adalah 5.0 bertipe float."),
        buat_soal("Apa hasil dari 17 % 5?", ["2", "3", "5", "12"], 0, "Operator % menghasilkan sisa pembagian. 17 dibagi 5 bersisa 2."),
        buat_soal('Apa keluaran dari nama = "Dina"; print(nama)?', ["nama", "Dina", "print", "Error"], 1, "Teks Dina disimpan ke variabel nama. print(nama) menampilkan isi variabel, yaitu Dina."),
        buat_soal("Manakah penamaan variabel yang valid?", ["nilai akhir", "nilai-akhir", "nilai_akhir", "3nilai"], 2, "nilai_akhir valid karena memakai garis bawah dan tidak diawali angka."),
        buat_soal("Apa tipe data dari nilai = 12.75?", ["Integer", "Float", "String", "Boolean"], 1, "12.75 merupakan bilangan desimal sehingga tipe datanya Float."),
        buat_soal('Apa tipe data dari kode status = "True"?', ["Boolean", "Integer", "String", "Float"], 2, 'True yang berada di dalam tanda kutip merupakan teks, sehingga bertipe String.'),
        buat_soal("Apa keluaran dari print(type(25))?", ["<class 'str'>", "<class 'int'>", "<class 'float'>", "<class 'bool'>"], 1, "Angka 25 adalah bilangan bulat. type(25) menunjukkan kelas int."),
        buat_soal("Apa keluaran dari print(8 + 2 * 3)?", ["30", "14", "24", "13"], 1, "Perkalian dikerjakan lebih dahulu: 2 * 3 = 6, kemudian 8 + 6 = 14."),
        buat_soal("Jika a = 15 dan b = 4, berapa hasil a % b?", ["2", "3", "4", "3.75"], 1, "15 dibagi 4 menghasilkan sisa 3, sehingga a % b bernilai 3."),
        buat_soal("Jika umur = 16, tipe data umur adalah ...", ["String", "Float", "Integer", "Boolean"], 2, "Nilai 16 adalah bilangan bulat sehingga bertipe Integer."),
        buat_soal('Manakah kode untuk menyimpan teks "Halo" ke variabel pesan?', ['pesan = Halo', 'pesan = "Halo"', '"Halo" = pesan', 'pesan == "Halo"'], 1, 'Teks harus ditulis di dalam tanda kutip. Tanda = digunakan untuk memberikan nilai kepada variabel.'),
        buat_soal("Apa keluaran dari x = 5; x = x + 2; print(x)?", ["5", "2", "7", "10"], 2, "Nilai awal x adalah 5. Kemudian x diperbarui menjadi 5 + 2, yaitu 7."),
        buat_soal("Operator % digunakan untuk memperoleh ...", ["Hasil kali", "Sisa pembagian", "Hasil penjumlahan", "Hasil pembagian desimal"], 1, "Operator modulus (%) menghasilkan sisa dari suatu operasi pembagian."),
        buat_soal("Manakah contoh nilai float?", ["8", '"8.5"', "8.5", "False"], 2, "8.5 adalah angka desimal yang tidak diapit tanda kutip, sehingga bertipe float."),
        buat_soal("Apa keluaran dari print(18 / 3)?", ["6", "6.0", "15", "54"], 1, "Pembagian dengan operator / menghasilkan float. Jadi 18 / 3 menghasilkan 6.0."),
        buat_soal("Apa keluaran dari print(7 * 2 - 4)?", ["6", "10", "18", "24"], 1, "Perkalian dikerjakan lebih dahulu: 7 * 2 = 14, lalu 14 - 4 = 10."),
        buat_soal("Mengapa nama variabel tidak boleh diawali angka?", ["Karena melanggar aturan penamaan", "Karena harus selalu huruf besar", "Karena variabel hanya untuk teks", "Karena angka tidak bisa dihitung"], 0, "Dalam aturan penamaan identifier Python, nama variabel tidak boleh diawali angka.")
    ],
    "Sulit": [
        buat_soal("Perhatikan a = 8; b = 3; print(a // b). Apa hasilnya?", ["2", "2.66", "3", "5"], 0, "Operator // melakukan pembagian bulat. 8 dibagi 3 adalah 2.66..., sehingga hasil pembagian bulatnya 2."),
        buat_soal("Perhatikan x = 5; x = x * 2; x = x + 1. Nilai akhir x adalah ...", ["10", "11", "12", "15"], 1, "Nilai x mula-mula 5, kemudian menjadi 5 * 2 = 10, lalu 10 + 1 = 11."),
        buat_soal("Apa keluaran dari print(2 + 3 * 4 - 5)?", ["9", "15", "17", "20"], 0, "Perkalian dikerjakan lebih dahulu: 3 * 4 = 12. Selanjutnya 2 + 12 - 5 = 9."),
        buat_soal("Jika a = 23 dan b = 6, nilai a % b adalah ...", ["3", "4", "5", "6"], 2, "23 dibagi 6 menghasilkan 3 dengan sisa 5. Jadi 23 % 6 = 5."),
        buat_soal("Apa keluaran dari print(30 / (2 + 3))?", ["5", "6.0", "10", "15"], 1, "Kerjakan tanda kurung terlebih dahulu: 2 + 3 = 5. Kemudian 30 / 5 = 6.0."),
        buat_soal('Diberikan data = "10". Apa cara tepat mengubahnya menjadi bilangan bulat?', ["str(data)", "float(data)", "int(data)", "bool(data)"], 2, "Fungsi int() mengonversi teks angka seperti '10' menjadi bilangan bulat 10."),
        buat_soal("Apa tipe data hasil dari operasi 9 / 3 pada Python?", ["Integer", "Float", "String", "Boolean"], 1, "Operator pembagian biasa / menghasilkan tipe float di Python, sehingga 9 / 3 menghasilkan 3.0."),
        buat_soal("Apa keluaran dari x = 4; y = 2; print(x ** y)?", ["6", "8", "16", "42"], 2, "Operator ** berarti perpangkatan. 4 ** 2 berarti 4 pangkat 2, hasilnya 16."),
        buat_soal("Apa keluaran dari print(5 + 2 ** 3)?", ["13", "21", "49", "64"], 0, "Perpangkatan dikerjakan lebih dahulu: 2 ** 3 = 8, kemudian 5 + 8 = 13."),
        buat_soal("Jika nilai = 14, kemudian nilai = nilai - 6, hasil akhirnya ...", ["6", "7", "8", "20"], 2, "Nilai awal 14 dikurangi 6, sehingga nilai akhirnya 8."),
        buat_soal("Apa keluaran dari print(19 // 4)?", ["3", "4", "4.75", "5"], 1, "19 dibagi 4 adalah 4.75. Operator // mengambil hasil pembagian bulat, yaitu 4."),
        buat_soal("Apa keluaran dari print(19 % 4 + 2)?", ["3", "5", "6", "7"], 1, "19 % 4 menghasilkan sisa 3. Kemudian 3 + 2 = 5."),
        buat_soal('Variabel x = "7" dan y = "2". Apa hasil print(x + y)?', ["9", "72", "14", "Error"], 1, "Kedua nilai merupakan String. Operator + menggabungkan teks, sehingga hasilnya '72'."),
        buat_soal("Apa keluaran dari print(10 - 2 * 3 ** 2)?", ["-8", "24", "64", "72"], 0, "Urutan operasi: 3 ** 2 = 9, lalu 2 * 9 = 18, kemudian 10 - 18 = -8."),
        buat_soal("Jika a = 10 dan b = 3, ekspresi untuk mendapatkan hasil 3 adalah ...", ["a / b", "a // b", "a % b", "a * b"], 1, "10 % 3 menghasilkan sisa pembagian 1, bukan 3. Catatan: pada soal ini opsi yang benar seharusnya diperbaiki; ekspresi a // b menghasilkan 3."),
        buat_soal("Apa keluaran dari x = 3.0; print(type(x))?", ["<class 'int'>", "<class 'str'>", "<class 'float'>", "<class 'bool'>"], 2, "Nilai 3.0 ditulis dengan bagian desimal, sehingga Python mengenalinya sebagai float."),
        buat_soal("Manakah pernyataan yang benar tentang String?", ["Selalu berupa angka bulat", "Digunakan untuk menyimpan teks", "Hanya berisi True atau False", "Tidak dapat disimpan dalam variabel"], 1, "String digunakan untuk menyimpan teks, misalnya nama, alamat, atau kalimat."),
        buat_soal("Apa keluaran dari print((8 + 4) / 3)?", ["4", "4.0", "12", "36"], 1, "Kerjakan tanda kurung: 8 + 4 = 12. Lalu 12 / 3 menghasilkan 4.0 karena operator / menghasilkan float."),
        buat_soal("Jika p = 5 dan q = 2, hasil p ** q + p adalah ...", ["30", "25", "27", "35"], 0, "p ** q berarti 5 pangkat 2 = 25. Kemudian 25 + 5 = 30."),
        buat_soal("Apa keluaran dari x = 20; x = x % 6; print(x * 2)?", ["4", "8", "12", "14"], 0, "20 % 6 menghasilkan sisa 2. Kemudian 2 * 2 = 4. Jadi jawaban yang benar adalah 4.")
    ]
}

# Mengelompokkan soal berdasarkan materi pembelajaran
KATEGORI_SOAL = {
    "Mudah": {
        "Pengenalan Python": [0, 1, 2, 3],
        "Variabel": [4, 5],
        "Tipe Data": [6, 7, 8, 9, 17, 18, 19],
        "Operator Dasar": [10, 11, 12, 13, 14, 15, 16]
    },
    "Menengah": {
        "Pengenalan Python": [],
        "Variabel": [5, 6, 12, 13, 14, 19],
        "Tipe Data": [7, 8, 9, 16],
        "Operator Dasar": [0, 1, 2, 3, 4, 10, 11, 15, 17, 18]
    },
    "Sulit": {
        "Pengenalan Python": [],
        "Variabel": [1, 9],
        "Tipe Data": [5, 6, 12, 15, 16],
        "Operator Dasar": [0, 2, 3, 4, 7, 8, 10, 11, 13, 14, 17, 18, 19]
    }
}

# Memasukkan kategori ke setiap soal
for tingkat, daftar_kategori in KATEGORI_SOAL.items():
    for nama_materi, daftar_indeks in daftar_kategori.items():
        for indeks in daftar_indeks:
            BANK_SOAL[tingkat][indeks]["materi"] = nama_materi

# Tambahan soal untuk materi Pengenalan Python
BANK_SOAL["Mudah"].extend([
    buat_soal(
        "Python dikenal sebagai bahasa pemrograman yang ...",
        ["Sulit dipahami", "Mudah dipelajari", "Hanya untuk jaringan", "Tidak bisa digunakan membuat aplikasi"],
        1,
        "Python memiliki sintaks yang sederhana sehingga relatif mudah dipelajari.",
        "Pengenalan Python"
    ),
    buat_soal(
        "Ekstensi file yang umum digunakan untuk program Python adalah ...",
        [".html", ".css", ".py", ".jpg"],
        2,
        "File program Python umumnya menggunakan ekstensi .py.",
        "Pengenalan Python"
    ),
    buat_soal(
        "Perintah print('Belajar Python') digunakan untuk ...",
        ["Menerima input", "Menampilkan teks", "Menghapus variabel", "Menghentikan komputer"],
        1,
        "Fungsi print() digunakan untuk menampilkan teks atau nilai.",
        "Pengenalan Python"
    ),
    buat_soal(
        "Python pertama kali dirilis pada dekade ...",
        ["1970-an", "1980-an", "1990-an", "2000-an"],
        2,
        "Python pertama kali dirilis pada tahun 1991.",
        "Pengenalan Python"
    ),
    buat_soal(
        "Salah satu kegunaan Python adalah ...",
        ["Membuat aplikasi", "Mengganti perangkat keras", "Memperbaiki layar secara fisik", "Mengisi daya komputer"],
        0,
        "Python dapat digunakan untuk membuat berbagai aplikasi dan mengolah data.",
        "Pengenalan Python"
    ),
    buat_soal(
        "Bahasa Python dikembangkan oleh ...",
        ["Guido van Rossum", "Dennis Ritchie", "James Gosling", "Linus Torvalds"],
        0,
        "Guido van Rossum merupakan pengembang bahasa pemrograman Python.",
        "Pengenalan Python"
    )
])


def buat_jendela_utama():
    jendela = tk.Tk()
    jendela.title(JUDUL_APLIKASI)
    jendela.geometry("1000x650")
    jendela.minsize(900, 600)
    jendela.configure(bg=WARNA_BACKGROUND)

    

    def tampilkan_materi(indeks_materi):
        materi = DATA_MATERI[indeks_materi]
        halaman = tk.Toplevel(jendela)
        halaman.title(materi["judul"])
        halaman.geometry("650x550")
        halaman.configure(bg=WARNA_BACKGROUND)

        tk.Label(
            halaman, text=materi["judul"], font=("Arial", 18, "bold"),
            bg=WARNA_BACKGROUND, fg=WARNA_UTAMA
        ).pack(pady=20)

        # Tombol untuk kembali ke daftar materi
        tk.Button(
            halaman,
            text="KEMBALI",
            font=("Arial", 10, "bold"),
            bg="#64748b",
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=halaman.destroy
        ).pack(pady=(5, 15))

        # Indikator posisi materi
        tk.Label(
            halaman,
            text=f"Materi {indeks_materi + 1} dari {len(DATA_MATERI)}",
            font=("Arial", 10, "bold"),
            bg=WARNA_BACKGROUND,
            fg="#52657D"
        ).pack(pady=5)

        # Area tombol navigasi materi
        area_navigasi = tk.Frame(
            halaman,
            bg=WARNA_BACKGROUND
        )
        area_navigasi.pack(pady=5)

        # Tombol materi sebelumnya
        tk.Button(
            area_navigasi,
            text="◀ SEBELUMNYA",
            font=("Arial", 9, "bold"),
            bg=WARNA_UTAMA,
            fg="white",
            relief="flat",
            cursor="hand2",
            state="disabled" if indeks_materi == 0 else "normal",
            command=lambda: (
                halaman.destroy(),
                tampilkan_materi(indeks_materi - 1)
            )
        ).pack(side="left", padx=5)

        # Tombol materi berikutnya
        tk.Button(
            area_navigasi,
            text="BERIKUTNYA ▶",
            font=("Arial", 9, "bold"),
            bg=WARNA_UTAMA,
            fg="white",
            relief="flat",
            cursor="hand2",
            state="disabled" if indeks_materi == len(DATA_MATERI) - 1 else "normal",
            command=lambda: (
                halaman.destroy(),
                tampilkan_materi(indeks_materi + 1)
            )
        ).pack(side="left", padx=5)

        # Tombol menuju latihan kuis
        tk.Button(
            halaman,
            text="LATIHAN MATERI",
            font=("Arial", 10, "bold"),
            bg="#2563A6",
            fg="white",
            activebackground="#1D4F91",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=lambda: buka_kuis(materi["judul"].split(". ", 1)[1])
        ).pack(pady=10)

        # Label bagian penjelasan materi
        tk.Label(
            halaman,
            text="RINGKASAN MATERI",
            font=("Arial", 11, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(anchor="w", padx=30, pady=(10, 0))

        tk.Label(
            halaman, text=materi["isi"], font=("Arial", 11),
            bg=WARNA_BACKGROUND, justify="left", wraplength=570
        ).pack(padx=30, pady=10, anchor="w")

        # Label bagian contoh kode
        tk.Label(
            halaman,
            text="CONTOH PROGRAM PYTHON",
            font=("Arial", 11, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(anchor="w", padx=25, pady=(15, 5))

        # Area pembungkus contoh kode
        area_kode = tk.Frame(
            halaman,
            bg="#1e293b",
            padx=12,
            pady=12
        )
        area_kode.pack(padx=25, pady=8, fill="x")

        kotak_kode = tk.Text(
            area_kode, height=8, width=65, font=("Consolas", 11),
            bg="#e2e8f0", fg="#172554", relief="flat", padx=10, pady=10
        )
        kotak_kode.pack(fill="x")
        kotak_kode.insert("1.0", materi["contoh"])
        kotak_kode.configure(state="disabled")

        # Fungsi untuk menyalin contoh kode
        def salin_kode():
            halaman.clipboard_clear()
            halaman.clipboard_append(materi["contoh"])
            messagebox.showinfo(
                "Berhasil",
                "Contoh kode Python berhasil disalin!"
            )

        # Tombol untuk menyalin contoh kode
        tk.Button(
            halaman,
            text="SALIN KODE",
            font=("Arial", 10, "bold"),
            bg=WARNA_UTAMA,
            fg="white",
            activebackground="#244a75",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=salin_kode
        ).pack(pady=(10, 20))

    def buka_materi():
        halaman_materi = tk.Toplevel(jendela)
        halaman_materi.title("Materi Pembelajaran")
        halaman_materi.geometry("600x450")
        halaman_materi.configure(bg=WARNA_BACKGROUND)

        tk.Label(
            halaman_materi, text="MATERI PEMBELAJARAN PYTHON",
            font=("Arial", 18, "bold"), bg=WARNA_BACKGROUND, fg=WARNA_UTAMA
        ).pack(pady=25)

        tk.Label(
            halaman_materi, text="Pilih materi yang ingin kamu pelajari:",
            font=("Arial", 11), bg=WARNA_BACKGROUND
        ).pack(pady=10)

        # Kolom pencarian materi
        tk.Label(
            halaman_materi,
            text="Cari Materi:",
            font=("Arial", 10, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(anchor="w", padx=35, pady=(5, 3))

        input_pencarian = tk.Entry(
            halaman_materi,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )
        input_pencarian.pack(
            fill="x",
            padx=35,
            ipady=7
        )

        # Panel informasi materi
        panel_informasi = tk.Frame(
            halaman_materi,
            bg="white",
            highlightbackground="#DCE5F0",
            highlightthickness=1
        )
        panel_informasi.pack(
            fill="x",
            padx=35,
            pady=(8, 18)
        )

        tk.Label(
            panel_informasi,
            text="MULAI BELAJAR PYTHON",
            font=("Arial", 11, "bold"),
            bg="white",
            fg=WARNA_UTAMA
        ).pack(anchor="w", padx=15, pady=(12, 5))

        tk.Label(
            panel_informasi,
            text="Pilih salah satu materi untuk memahami dasar-dasar Python secara bertahap.",
            font=("Arial", 9),
            bg="white",
            fg="#52657D",
            wraplength=480,
            justify="left"
        ).pack(anchor="w", padx=15, pady=(0, 12))

        def tampilkan_daftar_materi():
            kata_kunci = input_pencarian.get().lower().strip()

            for widget in daftar_tombol_materi.winfo_children():
                widget.destroy()

            jumlah_ditemukan = 0

            for indeks, materi in enumerate(DATA_MATERI):
                if kata_kunci in materi["judul"].lower():
                    jumlah_ditemukan += 1

                    tombol_materi = tk.Button(
                        daftar_tombol_materi,
                        text=f"📘  {materi['judul']}     ➜",
                        font=("Arial", 11, "bold"),
                        bg="white",
                        fg=WARNA_UTAMA,
                        activebackground="#E8F0FA",
                        activeforeground=WARNA_UTAMA,
                        width=48,
                        pady=12,
                        relief="flat",
                        anchor="w",
                        padx=15,
                        cursor="hand2",
                        command=lambda i=indeks: tampilkan_materi(i)
                    )
                    tombol_materi.pack(
                        fill="x",
                        padx=5,
                        pady=5
                    )

            if jumlah_ditemukan == 0:
                tk.Label(
                    daftar_tombol_materi,
                    text="Materi tidak ditemukan.",
                    font=("Arial", 10),
                    bg=WARNA_BACKGROUND,
                    fg="#52657D"
                ).pack(pady=15)

        daftar_tombol_materi = tk.Frame(
            halaman_materi,
            bg=WARNA_BACKGROUND
        )
        daftar_tombol_materi.pack(fill="x", padx=30)

        tampilkan_daftar_materi()

        input_pencarian.bind(
            "<KeyRelease>",
            lambda event: tampilkan_daftar_materi()
        )

        # Informasi jumlah materi
        tk.Label(
            halaman_materi,
            text=f"Total tersedia: {len(DATA_MATERI)} materi pembelajaran",
            font=("Arial", 9, "bold"),
            bg=WARNA_BACKGROUND,
            fg="#52657D"
        ).pack(pady=(12, 5))

    def buka_kuis(nama_materi=None):
        if nama_materi:
            nama_materi = {
                "Variabel dalam Python": "Variabel",
                "Tipe Data Python": "Tipe Data",
                "Operator Dasar Python": "Operator Dasar"
            }.get(nama_materi, nama_materi)

            soal_materi = [
                soal
                for daftar_soal in BANK_SOAL.values()
                for soal in daftar_soal
                if soal.get("materi") == nama_materi
            ]

            if not soal_materi:
                messagebox.showinfo(
                    "Soal Belum Tersedia",
                    f"Soal untuk materi {nama_materi} belum tersedia."
                )
                return

            if len(soal_materi) < JUMLAH_SOAL_KUIS:
                messagebox.showwarning(
                    "Soal Belum Mencukupi",
                    f"Materi {nama_materi} hanya memiliki "
                    f"{len(soal_materi)} soal. Minimal diperlukan "
                    f"{JUMLAH_SOAL_KUIS} soal."
                )
                return

            jumlah = JUMLAH_SOAL_KUIS
            soal_acak = random.sample(soal_materi, jumlah)

            jalankan_kuis(
                "Materi",
                soal_acak,
                nama_materi=nama_materi
            )
            return

        halaman_pilih = tk.Toplevel(jendela)
        halaman_pilih.title("Pilih Tingkat Kesulitan")
        halaman_pilih.geometry("500x400")
        halaman_pilih.configure(bg=WARNA_BACKGROUND)

        tk.Label(
            halaman_pilih, text="PILIH TINGKAT KESULITAN",
            font=("Arial", 18, "bold"), bg=WARNA_BACKGROUND, fg=WARNA_UTAMA
        ).pack(pady=(35, 15))

        tk.Label(
            halaman_pilih, text="Pilih tingkat kesulitan sebelum memulai kuis.",
            font=("Arial", 11), bg=WARNA_BACKGROUND
        ).pack(pady=8)

        tk.Label(
            halaman_pilih, text="Setiap kuis terdiri dari 10 soal pilihan ganda.",
            font=("Arial", 10), bg=WARNA_BACKGROUND
        ).pack(pady=5)

        def mulai_kuis(tingkat):
            halaman_pilih.destroy()
            jalankan_kuis(tingkat)

        for tingkat in ("Mudah", "Menengah", "Sulit"):
            tk.Button(
                halaman_pilih, text=tingkat.upper(),
                font=("Arial", 12, "bold"), bg=WARNA_UTAMA,
                fg="white", width=25, pady=10,
                command=lambda t=tingkat: mulai_kuis(t)
            ).pack(pady=8)

    def jalankan_kuis(tingkat, soal_terpilih=None, nama_materi=None):
        halaman_kuis = tk.Toplevel(jendela)
        halaman_kuis.title(f"Kuis Python - {tingkat}")
        halaman_kuis.geometry("700x620")
        halaman_kuis.configure(bg=WARNA_BACKGROUND)

        if soal_terpilih is None:
            soal_terpilih = random.sample(BANK_SOAL[tingkat], JUMLAH_SOAL_KUIS)

        jumlah_soal_aktif = len(soal_terpilih)

        nomor_soal = 0
        skor = 0
        jawaban_pilihan = tk.IntVar(value=-1)
        sudah_menjawab = False

        tk.Label(
            halaman_kuis, text=f"KUIS PYTHON - TINGKAT {tingkat.upper()}",
            font=("Arial", 17, "bold"), bg=WARNA_BACKGROUND, fg=WARNA_UTAMA
        ).pack(pady=18)

        label_nomor = tk.Label(
            halaman_kuis, text="", font=("Arial", 11, "bold"),
            bg=WARNA_BACKGROUND
        )
        label_nomor.pack(pady=5)

        label_soal = tk.Label(
            halaman_kuis, text="", font=("Arial", 13, "bold"),
            bg=WARNA_BACKGROUND, wraplength=620
        )
        label_soal.pack(pady=18)

        area_pilihan = tk.Frame(halaman_kuis, bg=WARNA_BACKGROUND)
        area_pilihan.pack(pady=8)

        area_pembahasan = tk.Frame(
            halaman_kuis, bg="#e2e8f0", padx=14, pady=10
        )
        label_status = tk.Label(
            area_pembahasan, text="", font=("Arial", 11, "bold"),
            bg="#e2e8f0", justify="left", wraplength=620
        )
        label_status.pack(anchor="w")

        label_pembahasan = tk.Label(
            area_pembahasan, text="", font=("Arial", 10),
            bg="#e2e8f0", justify="left", wraplength=620
        )
        label_pembahasan.pack(anchor="w", pady=(5, 0))

        tombol_lanjut = tk.Button(
            halaman_kuis, text="PERIKSA JAWABAN",
            font=("Arial", 11, "bold"), bg=WARNA_UTAMA,
            fg="white", width=24, pady=9
        )
        tombol_lanjut.pack(pady=16)

        def tampilkan_soal():
            nonlocal sudah_menjawab
            sudah_menjawab = False
            jawaban_pilihan.set(-1)
            data = soal_terpilih[nomor_soal]

            label_nomor.config(
                text=f"Soal {nomor_soal + 1} dari {jumlah_soal_aktif}"
            )
            label_soal.config(text=data["soal"])

            for widget in area_pilihan.winfo_children():
                widget.destroy()

            for indeks, pilihan in enumerate(data["pilihan"]):
                tk.Radiobutton(
                    area_pilihan, text=f"{chr(65 + indeks)}. {pilihan}",
                    variable=jawaban_pilihan, value=indeks,
                    font=("Arial", 11), bg=WARNA_BACKGROUND,
                    anchor="w", width=65, padx=10, pady=6
                ).pack(anchor="w", pady=2)

            label_status.config(text="")
            label_pembahasan.config(text="")
            area_pembahasan.pack_forget()
            tombol_lanjut.config(
                text="LIHAT HASIL" if nomor_soal == jumlah_soal_aktif - 1
                else "SOAL BERIKUTNYA"
            )

        def lanjut_soal():
            nonlocal nomor_soal, skor, sudah_menjawab

            if not sudah_menjawab:
                pilihan = jawaban_pilihan.get()
                if pilihan == -1:
                    messagebox.showwarning(
                        "Peringatan",
                        "Silakan pilih salah satu jawaban terlebih dahulu.",
                        parent=halaman_kuis
                    )
                    return

                data = soal_terpilih[nomor_soal]
                jawaban_benar = data["jawaban"]
                teks_benar = data["pilihan"][jawaban_benar]

                if pilihan == jawaban_benar:
                    skor += 1
                    label_status.config(
                        text="BENAR! Jawaban kamu tepat.",
                        fg="#166534"
                    )
                else:
                    label_status.config(
                        text=f"BELUM TEPAT. Jawaban yang benar: "
                             f"{chr(65 + jawaban_benar)}. {teks_benar}",
                        fg="#991b1b"
                    )

                pembahasan = data.get("pembahasan") or (
                    f"Jawaban yang benar adalah {teks_benar}. "
                    "Pelajari kembali materi terkait agar semakin memahami "
                    "konsep yang ditanyakan."
                )
                label_pembahasan.config(text=pembahasan)
                area_pembahasan.pack(
                    fill="x", padx=22, pady=10
                )
                sudah_menjawab = True
                tombol_lanjut.config(
                    text="LIHAT HASIL" if nomor_soal == jumlah_soal_aktif - 1
                    else "SOAL BERIKUTNYA"
                )
                return

            if nomor_soal < jumlah_soal_aktif - 1:
                nomor_soal += 1
                tampilkan_soal()
            else:
                tampilkan_hasil()

        def tampilkan_hasil():
            for widget in halaman_kuis.winfo_children():
                widget.destroy()

            nilai = int((skor / jumlah_soal_aktif) * 100)
            simpan_riwayat_nilai(
                tingkat,
                skor,
                nilai,
                total_soal=jumlah_soal_aktif,
                materi=nama_materi
            )
            tk.Label(
                halaman_kuis, text="HASIL KUIS",
                font=("Arial", 22, "bold"), bg=WARNA_BACKGROUND,
                fg=WARNA_UTAMA
            ).pack(pady=(30, 15))

            tk.Label(
                halaman_kuis, text=f"Tingkat Kesulitan: {tingkat}",
                font=("Arial", 12), bg=WARNA_BACKGROUND
            ).pack(pady=5)

            tk.Label(
                halaman_kuis,
                text=f"Jawaban benar: {skor} dari {jumlah_soal_aktif} soal",
                font=("Arial", 14), bg=WARNA_BACKGROUND
            ).pack(pady=8)

            tk.Label(
                halaman_kuis, text=f"Nilai Akhir: {nilai}",
                font=("Arial", 20, "bold"), bg=WARNA_BACKGROUND,
                fg=WARNA_UTAMA
            ).pack(pady=10)

            pesan = (
                "Bagus! Kamu sudah memahami materi Python."
                if nilai >= 70
                else "Tetap semangat! Pelajari kembali materi Python."
            )
            tk.Label(
                halaman_kuis, text=pesan, font=("Arial", 11),
                bg=WARNA_BACKGROUND, wraplength=550
            ).pack(pady=8)

            tk.Label(
                halaman_kuis,
                text="Apa yang ingin kamu lakukan selanjutnya?",
                font=("Arial", 11, "bold"), bg=WARNA_BACKGROUND
            ).pack(pady=(15, 8))

            def ulangi_soal_sama():
                halaman_kuis.destroy()
                jalankan_kuis(
                    tingkat,
                    soal_terpilih,
                    nama_materi=nama_materi
                )

            def coba_soal_berbeda():
                if nama_materi:
                    soal_pool = [
                        item
                        for daftar_soal in BANK_SOAL.values()
                        for item in daftar_soal
                        if item.get("materi") == nama_materi
                    ]
                else:
                    soal_pool = BANK_SOAL[tingkat]

                soal_lama = {
                    item["soal"] for item in soal_terpilih
                }

                soal_tersedia = [
                    item for item in soal_pool
                    if item["soal"] not in soal_lama
                ]

                if len(soal_tersedia) >= jumlah_soal_aktif:
                    soal_baru = random.sample(
                        soal_tersedia,
                        jumlah_soal_aktif
                    )
                else:
                    messagebox.showinfo(
                        "Informasi",
                        "Soal baru tidak mencukupi. "
                        "Beberapa soal mungkin akan muncul kembali.",
                        parent=halaman_kuis
                    )

                    jumlah_baru = min(
                        jumlah_soal_aktif,
                        len(soal_pool)
                    )

                    soal_baru = random.sample(
                        soal_pool,
                        jumlah_baru
                    )

                halaman_kuis.destroy()

                jalankan_kuis(
                    tingkat,
                    soal_baru,
                    nama_materi=nama_materi
                )

            tk.Button(
                halaman_kuis, text="ULANGI SOAL YANG SAMA",
                font=("Arial", 10, "bold"), bg=WARNA_UTAMA,
                fg="white", width=27, pady=8,
                command=ulangi_soal_sama
            ).pack(pady=5)

            tk.Button(
                halaman_kuis, text="COBA SOAL BERBEDA",
                font=("Arial", 10, "bold"), bg="#315f8c",
                fg="white", width=27, pady=8,
                command=coba_soal_berbeda
            ).pack(pady=5)

            tk.Button(
                halaman_kuis, text="KEMBALI KE MENU UTAMA",
                font=("Arial", 10, "bold"), bg="white",
                fg=WARNA_UTAMA, width=27, pady=8,
                command=halaman_kuis.destroy
            ).pack(pady=5)

        tombol_lanjut.config(command=lanjut_soal)
        tampilkan_soal()

    def buka_tentang():
        messagebox.showinfo(
            "Tentang Aplikasi",
            "MPI Pemrograman Dasar Python adalah aplikasi "
            "pembelajaran interaktif untuk mempelajari dasar Python."
        )
    # Fungsi untuk menampilkan riwayat nilai kuis

    # Fungsi untuk menampilkan profil pengguna
    def buka_profil_pengguna():
        halaman_profil = tk.Toplevel(jendela)
        halaman_profil.title("Profil Pengguna")
        halaman_profil.geometry("450x400")
        halaman_profil.configure(bg=WARNA_BACKGROUND)

        profil = baca_profil_pengguna() or {}

        tk.Label(
            halaman_profil,
            text="PROFIL PENGGUNA",
            font=("Arial", 17, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(pady=20)

        tk.Label(
            halaman_profil,
            text="Nama Lengkap",
            bg=WARNA_BACKGROUND
        ).pack()

        input_nama = tk.Entry(halaman_profil, width=35)
        input_nama.pack(pady=5)
        input_nama.insert(0, profil.get("nama", ""))

        tk.Label(
            halaman_profil,
            text="Kelas",
            bg=WARNA_BACKGROUND
        ).pack()

        input_kelas = tk.Entry(halaman_profil, width=35)
        input_kelas.pack(pady=5)
        input_kelas.insert(0, profil.get("kelas", ""))

        tk.Label(
            halaman_profil,
            text="Jurusan",
            bg=WARNA_BACKGROUND
        ).pack()

        input_jurusan = tk.Entry(halaman_profil, width=35)
        input_jurusan.pack(pady=5)
        input_jurusan.insert(0, profil.get("jurusan", ""))

        def simpan_data_profil():
            nama = input_nama.get().strip()
            kelas = input_kelas.get().strip()
            jurusan = input_jurusan.get().strip()

            if not nama or not kelas or not jurusan:
                messagebox.showwarning(
                    "Profil Pengguna",
                    "Semua kolom harus diisi."
                )
                return

            if simpan_profil_pengguna(nama, kelas, jurusan):
                messagebox.showinfo(
                    "Profil Pengguna",
                    "Profil berhasil disimpan."
                )
                halaman_profil.destroy()

        tk.Button(
            halaman_profil,
            text="SIMPAN PROFIL",
            command=simpan_data_profil,
            bg=WARNA_UTAMA,
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=20,
            pady=10
        ).pack(pady=20)
    
    # Fungsi untuk menampilkan dan menghapus riwayat nilai kuis
    def buka_riwayat_nilai():
        if os.path.exists(FILE_RIWAYAT_NILAI):
            try:
                with open(FILE_RIWAYAT_NILAI, "r", encoding="utf-8") as file:
                    riwayat = json.load(file)
            except (json.JSONDecodeError, OSError):
                messagebox.showerror(
                    "Kesalahan",
                    "Riwayat nilai tidak dapat dibaca."
                )
                return
        else:
            riwayat = []

        jendela_riwayat = tk.Toplevel(jendela)
        jendela_riwayat.title("Riwayat Nilai Kuis")
        jendela_riwayat.geometry("650x550")
        jendela_riwayat.configure(bg=WARNA_BACKGROUND)

        tk.Label(
            jendela_riwayat,
            text="RIWAYAT NILAI KUIS",
            font=("Arial", 16, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(pady=12)

        tk.Label(
            jendela_riwayat,
            text="Pilih riwayat yang ingin dihapus.",
            font=("Arial", 10),
            bg=WARNA_BACKGROUND
        ).pack(pady=5)

        area_utama = tk.Frame(
            jendela_riwayat,
            bg=WARNA_BACKGROUND
        )
        area_utama.pack(fill="both", expand=True, padx=15, pady=10)

        kanvas = tk.Canvas(
            area_utama,
            bg="white",
            highlightthickness=0
        )
        kanvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(
            area_utama,
            orient="vertical",
            command=kanvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        kanvas.configure(yscrollcommand=scrollbar.set)

        daftar_frame = tk.Frame(
            kanvas,
            bg="white"
        )
        kanvas.create_window(
            (0, 0),
            window=daftar_frame,
            anchor="nw"
        )

        daftar_frame.bind(
            "<Configure>",
            lambda event: kanvas.configure(
                scrollregion=kanvas.bbox("all")
            )
        )

        pilihan_riwayat = []

        def perbarui_tampilan():
            for widget in daftar_frame.winfo_children():
                widget.destroy()

            pilihan_riwayat.clear()

            if not riwayat:
                tk.Label(
                    daftar_frame,
                    text="Belum ada riwayat nilai kuis.",
                    font=("Arial", 11),
                    bg="white"
                ).pack(pady=20)
                return

            for nomor, data in enumerate(riwayat, start=1):
                variabel = tk.BooleanVar(value=False)
                pilihan_riwayat.append(variabel)

                teks_riwayat = (
                    f"Riwayat ke-{nomor}\n"
                    f"Tanggal: {data.get('tanggal', '-')}\n"
                    f"Tingkat: {data.get('tingkat', '-')}\n"
                    f"Jawaban benar: {data.get('skor', 0)} "
                    f"dari {data.get('total_soal', 0)} soal\n"
                    f"Nilai akhir: {data.get('nilai', 0)}\n"
                    f"{'-' * 40}"
                )

                tk.Checkbutton(
                    daftar_frame,
                    text=teks_riwayat,
                    variable=variabel,
                    font=("Arial", 10),
                    bg="white",
                    justify="left",
                    anchor="w"
                ).pack(fill="x", padx=10, pady=5, anchor="w")

        def ekspor_riwayat_csv():
            if not riwayat:
                messagebox.showinfo(
                    "Informasi",
                    "Belum ada riwayat nilai yang dapat diekspor.",
                    parent=jendela_riwayat
                )
                return

            lokasi_file = filedialog.asksaveasfilename(
                parent=jendela_riwayat,
                title="Simpan Hasil Kuis",
                defaultextension=".csv",
                initialfile="riwayat_nilai.csv",
                filetypes=[("File CSV", "*.csv")]
            )

            if not lokasi_file:
                return

            try:
                with open(
                    lokasi_file,
                    "w",
                    newline="",
                    encoding="utf-8-sig"
                ) as file:
                    penulis = csv.writer(file, delimiter=";")

                    penulis.writerow([
                        "No",
                        "Tanggal",
                        "Tingkat Kesulitan",
                        "Jawaban Benar",
                        "Total Soal",
                        "Nilai Akhir"
                    ])

                    for nomor, data in enumerate(riwayat, start=1):
                        penulis.writerow([
                            nomor,
                            data.get("tanggal", "-"),
                            data.get("tingkat", "-"),
                            data.get("skor", 0),
                            data.get("total_soal", 0),
                            data.get("nilai", 0)
                        ])

            except OSError:
                messagebox.showerror(
                    "Kesalahan",
                    "File CSV gagal disimpan.",
                    parent=jendela_riwayat
                )
                return

            messagebox.showinfo(
                "Berhasil",
                f"Riwayat nilai berhasil diekspor ke:\n{lokasi_file}",
                parent=jendela_riwayat
            )

        def hapus_riwayat_terpilih():
            indeks_dihapus = [
                indeks
                for indeks, variabel in enumerate(pilihan_riwayat)
                if variabel.get()
            ]

            if not indeks_dihapus:
                messagebox.showwarning(
                    "Peringatan",
                    "Pilih riwayat yang ingin dihapus.",
                    parent=jendela_riwayat
                )
                return

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                f"Apakah kamu yakin ingin menghapus "
                f"{len(indeks_dihapus)} riwayat terpilih?",
                parent=jendela_riwayat
            )

            if not konfirmasi:
                return

            riwayat_baru = [
                data
                for indeks, data in enumerate(riwayat)
                if indeks not in indeks_dihapus
            ]

            try:
                with open(FILE_RIWAYAT_NILAI, "w", encoding="utf-8") as file:
                    json.dump(
                        riwayat_baru,
                        file,
                        indent=4,
                        ensure_ascii=False
                    )
            except OSError:
                messagebox.showerror(
                    "Kesalahan",
                    "Riwayat gagal dihapus.",
                    parent=jendela_riwayat
                )
                return

            riwayat.clear()
            riwayat.extend(riwayat_baru)
            perbarui_tampilan()

            messagebox.showinfo(
                "Berhasil",
                "Riwayat yang dipilih berhasil dihapus.",
                parent=jendela_riwayat
            )

        def hapus_semua_riwayat():
            if not riwayat:
                messagebox.showinfo(
                    "Informasi",
                    "Tidak ada riwayat yang dapat dihapus.",
                    parent=jendela_riwayat
                )
                return

            konfirmasi = messagebox.askyesno(
                "Konfirmasi Hapus Semua",
                "Apakah kamu yakin ingin menghapus SEMUA riwayat nilai?",
                parent=jendela_riwayat
            )

            if not konfirmasi:
                return

            try:
                with open(FILE_RIWAYAT_NILAI, "w", encoding="utf-8") as file:
                    json.dump(
                        [],
                        file,
                        indent=4,
                        ensure_ascii=False
                    )
            except OSError:
                messagebox.showerror(
                    "Kesalahan",
                    "Semua riwayat gagal dihapus.",
                    parent=jendela_riwayat
                )
                return

            riwayat.clear()
            perbarui_tampilan()

            messagebox.showinfo(
                "Berhasil",
                "Semua riwayat nilai berhasil dihapus.",
                parent=jendela_riwayat
            )

        perbarui_tampilan()

        tk.Button(
            jendela_riwayat,
            text="EKSPOR HASIL KUIS KE CSV",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            width=30,
            pady=8,
            command=ekspor_riwayat_csv
        ).pack(pady=5)

        tk.Button(
            jendela_riwayat,
            text="HAPUS RIWAYAT TERPILIH",
            font=("Arial", 10, "bold"),
            bg=WARNA_UTAMA,
            fg="white",
            width=30,
            pady=8,
            command=hapus_riwayat_terpilih
        ).pack(pady=5)

        tk.Button(
            jendela_riwayat,
            text="HAPUS SEMUA RIWAYAT",
            font=("Arial", 10, "bold"),
            bg="#991b1b",
            fg="white",
            width=30,
            pady=8,
            command=hapus_semua_riwayat
        ).pack(pady=5)

    def buka_statistik_nilai():
        if not os.path.exists(FILE_RIWAYAT_NILAI):
            messagebox.showinfo(
                "Statistik Nilai",
                "Belum ada riwayat nilai kuis untuk dihitung."
            )
            return

        try:
            with open(FILE_RIWAYAT_NILAI, "r", encoding="utf-8") as file:
                riwayat = json.load(file)
        except (json.JSONDecodeError, OSError):
            messagebox.showerror(
                "Statistik Nilai",
                "Data riwayat nilai tidak dapat dibaca."
            )
            return

        if not riwayat:
            messagebox.showinfo(
                "Statistik Nilai",
                "Belum ada riwayat nilai kuis untuk dihitung."
            )
            return

        jumlah_percobaan = len(riwayat)
        daftar_nilai = [data["nilai"] for data in riwayat]
        nilai_tertinggi = max(daftar_nilai)
        rata_rata = sum(daftar_nilai) / jumlah_percobaan
        total_jawaban_benar = sum(data["skor"] for data in riwayat)
        jumlah_mudah = sum(1 for data in riwayat if data["tingkat"] == "Mudah")
        jumlah_menengah = sum(1 for data in riwayat if data["tingkat"] == "Menengah")
        jumlah_sulit = sum(1 for data in riwayat if data["tingkat"] == "Sulit")
        jumlah_materi = sum(1 for data in riwayat if data["tingkat"] == "Materi")
        informasi = [
            f"Total seluruh percobaan: {jumlah_percobaan}",
            f"Nilai tertinggi: {nilai_tertinggi}",
            f"Rata-rata nilai: {rata_rata:.2f}",
            f"Total jawaban benar: {total_jawaban_benar}",
            f"Percobaan tingkat Mudah: {jumlah_mudah}",
            f"Percobaan tingkat Menengah: {jumlah_menengah}",
            f"Percobaan tingkat Sulit: {jumlah_sulit}",
            f"Percobaan latihan Materi: {jumlah_materi}"
        ]
        jendela_statistik = tk.Toplevel(jendela)
        jendela_statistik.title("Statistik Nilai Kuis")
        jendela_statistik.geometry("450x350")
        jendela_statistik.configure(bg=WARNA_BACKGROUND)

        tk.Label(
            jendela_statistik,
            text="STATISTIK NILAI KUIS",
            font=("Arial", 16, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(pady=20)

        for teks in informasi:
            tk.Label(
                jendela_statistik,
                text=teks,
                font=("Arial", 12),
                bg=WARNA_BACKGROUND
            ).pack(pady=10)

    # Fungsi untuk menampilkan grafik perkembangan nilai
    def buka_grafik_nilai():
        if not os.path.exists(FILE_RIWAYAT_NILAI):
            messagebox.showinfo(
                "Grafik Nilai",
                "Belum ada riwayat nilai kuis."
            )
            return

        try:
            with open(FILE_RIWAYAT_NILAI, "r", encoding="utf-8") as file:
                riwayat = json.load(file)
        except (json.JSONDecodeError, OSError):
            messagebox.showerror(
                "Grafik Nilai",
                "Data riwayat nilai tidak dapat dibaca."
            )
            return

        if not riwayat:
            messagebox.showinfo(
                "Grafik Nilai",
                "Belum ada nilai untuk ditampilkan."
            )
            return

        daftar_nilai = [data.get("nilai", 0) for data in riwayat]

        halaman_grafik = tk.Toplevel(jendela)
        halaman_grafik.title("Grafik Perkembangan Nilai")
        halaman_grafik.geometry("700x500")
        halaman_grafik.configure(bg=WARNA_BACKGROUND)

        tk.Label(
            halaman_grafik,
            text="GRAFIK PERKEMBANGAN NILAI KUIS",
            font=("Arial", 16, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(pady=15)

        kanvas = tk.Canvas(
            halaman_grafik,
            width=640,
            height=370,
            bg="white",
            highlightthickness=0
        )
        kanvas.pack(padx=20, pady=10)

        kiri = 60
        kanan = 610
        atas = 25
        bawah = 310

        # Membuat sumbu grafik
        kanvas.create_line(kiri, atas, kiri, bawah, width=2)
        kanvas.create_line(kiri, bawah, kanan, bawah, width=2)

        # Membuat garis skala nilai
        for nilai in range(0, 101, 20):
            y = bawah - (nilai / 100) * (bawah - atas)
            kanvas.create_line(
                kiri, y, kanan, y,
                fill="#d1d5db",
                dash=(3, 3)
            )
            kanvas.create_text(
                kiri - 25, y,
                text=str(nilai),
                font=("Arial", 9)
            )

        # Menghitung posisi setiap nilai
        jumlah_nilai = len(daftar_nilai)
        titik = []

        for indeks, nilai in enumerate(daftar_nilai):
            if jumlah_nilai == 1:
                x = (kiri + kanan) / 2
            else:
                x = kiri + indeks * (kanan - kiri) / (jumlah_nilai - 1)

            y = bawah - (nilai / 100) * (bawah - atas)
            titik.append((x, y))

            kanvas.create_text(
                x, bawah + 18,
                text=str(indeks + 1),
                font=("Arial", 9)
            )

        # Menghubungkan titik-titik nilai
        for indeks in range(len(titik) - 1):
            kanvas.create_line(
                titik[indeks][0], titik[indeks][1],
                titik[indeks + 1][0], titik[indeks + 1][1],
                fill=WARNA_UTAMA,
                width=3
            )

        # Menampilkan titik dan nilai
        for indeks, (x, y) in enumerate(titik):
            kanvas.create_oval(
                x - 5, y - 5, x + 5, y + 5,
                fill="#2563eb",
                outline=""
            )
            kanvas.create_text(
                x, y - 15,
                text=str(daftar_nilai[indeks]),
                font=("Arial", 9, "bold")
            )

        kanvas.create_text(
            (kiri + kanan) / 2, 350,
            text="Percobaan Kuis",
            font=("Arial", 10)
        )

    # Fungsi untuk menampilkan ringkasan progres belajar
    def buka_ringkasan_progres():
        if not os.path.exists(FILE_RIWAYAT_NILAI):
            messagebox.showinfo(
                "Progres Belajar",
                "Belum ada riwayat nilai kuis."
            )
            return

        try:
            with open(FILE_RIWAYAT_NILAI, "r", encoding="utf-8") as file:
                riwayat = json.load(file)
        except (json.JSONDecodeError, OSError):
            messagebox.showerror(
                "Progres Belajar",
                "Data riwayat nilai tidak dapat dibaca."
            )
            return

        if not riwayat:
            messagebox.showinfo(
                "Progres Belajar",
                "Belum ada data progres belajar."
            )
            return

        nilai_terakhir = riwayat[-1].get("nilai", 0)

        nilai_tertinggi = max(data.get("nilai", 0) for data in riwayat)

        rata_rata = sum(data.get("nilai", 0) for data in riwayat) / len(riwayat)

        # Mengambil nilai kuis sebelumnya
        if len(riwayat) >= 2:
            nilai_sebelumnya = riwayat[-2].get("nilai", 0)
        else:
            nilai_sebelumnya = None

        # Menghitung persentase perubahan nilai
        if nilai_sebelumnya is not None and nilai_sebelumnya > 0:
            perubahan = (
                (nilai_terakhir - nilai_sebelumnya)
                / nilai_sebelumnya
            ) * 100
        else:
            perubahan = None

        # Menentukan status perkembangan nilai
        if perubahan is None:
            perkembangan = "Belum tersedia (perlu minimal 2 riwayat kuis)."
        elif perubahan > 0:
            perkembangan = f"Naik {perubahan:.2f}%"
        elif perubahan < 0:
            perkembangan = f"Turun {abs(perubahan):.2f}%"
        else:
            perkembangan = "Nilai tetap"

        # Menentukan rekomendasi belajar otomatis
        if nilai_terakhir < 50:
            rekomendasi = (
                "Pelajari kembali materi dasar Python "
                "dan coba ulangi kuis tingkat Mudah."
            )
        elif nilai_terakhir < 70:
            rekomendasi = (
                "Perbanyak latihan soal dan pahami "
                "pembahasan jawaban."
            )
        elif nilai_terakhir < 90:
            rekomendasi = (
                "Pertahankan pemahaman dan coba "
                "kuis tingkat Sulit."
            )
        else:
            rekomendasi = (
                "Pertahankan prestasi dan perdalam "
                "materi Python."
            )
        halaman_progres = tk.Toplevel(jendela)
        halaman_progres.title("Ringkasan Progres Belajar")
        halaman_progres.geometry("500x350")
        halaman_progres.configure(bg=WARNA_BACKGROUND)

        tk.Label(
            halaman_progres,
            text="RINGKASAN PROGRES BELAJAR",
            font=("Arial", 16, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(pady=25)

        tk.Label(
            halaman_progres,
            text=f"Total kuis dikerjakan: {len(riwayat)}",
            font=("Arial", 12),
            bg=WARNA_BACKGROUND
        ).pack(pady=12)

        tk.Label(
            halaman_progres,
            text=f"Nilai kuis terakhir: {nilai_terakhir}",
            font=("Arial", 12),
            bg=WARNA_BACKGROUND
        ).pack(pady=12)

        tk.Label(
            halaman_progres,
            text=f"Nilai tertinggi: {nilai_tertinggi}",
            font=("Arial", 12),
            bg=WARNA_BACKGROUND
        ).pack(pady=12)

        tk.Label(
            halaman_progres,
            text=f"Rata-rata nilai: {rata_rata:.2f}",
            font=("Arial", 12),
            bg=WARNA_BACKGROUND
        ).pack(pady=12)

        tk.Label(
            halaman_progres,
            text=f"Perkembangan nilai: {perkembangan}",
            font=("Arial", 12, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(pady=12)

        tk.Label(
            halaman_progres,
            text="REKOMENDASI BELAJAR",
            font=("Arial", 12, "bold"),
            bg=WARNA_BACKGROUND,
            fg=WARNA_UTAMA
        ).pack(pady=12)

        tk.Label(
            halaman_progres,
            text=rekomendasi,
            font=("Arial", 11),
            bg=WARNA_BACKGROUND,
            wraplength=430,
            justify="center"
        ).pack(pady=8)

    def keluar_aplikasi():
        konfirmasi = messagebox.askyesno(
            "Keluar", "Apakah kamu yakin ingin keluar dari aplikasi?"
        )
        if konfirmasi:
            jendela.destroy()


    # Kerangka dashboard utama
    dashboard = tk.Frame(jendela, bg=WARNA_BACKGROUND)
    dashboard.pack(fill="both", expand=True)

    # Sidebar navigasi
    sidebar = tk.Frame(
        dashboard,
        bg=WARNA_UTAMA,
        width=230
    )
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    # Identitas aplikasi pada sidebar
    tk.Label(
        sidebar,
        text="MPI LEARNING",
        font=("Arial", 17, "bold"),
        bg=WARNA_UTAMA,
        fg="white"
    ).pack(pady=(30, 5))

    tk.Label(
        sidebar,
        text="PEMROGRAMAN PYTHON",
        font=("Arial", 9),
        bg=WARNA_UTAMA,
        fg="#DCE8F7"
    ).pack(pady=(0, 30))

    # Area konten utama
    area_konten = tk.Frame(
        dashboard,
        bg=WARNA_BACKGROUND
    )
    area_konten.pack(
        side="left",
        fill="both",
        expand=True
    )

    # Identitas aplikasi
    tk.Label(
        area_konten,
        text="MPI PEMROGRAMAN DASAR PYTHON",
        font=("Arial", 18, "bold"),
        bg=WARNA_BACKGROUND,
        fg=WARNA_UTAMA
    ).pack(anchor="w", padx=35, pady=(25, 5))

    tk.Label(
        area_konten,
        text="Media Pembelajaran Interaktif untuk Belajar Python",
        font=("Arial", 10),
        bg=WARNA_BACKGROUND,
        fg="#52657D"
    ).pack(anchor="w", padx=35, pady=(0, 15))

    # Judul halaman dashboard
    tk.Label(
        area_konten,
        text="Selamat Datang!",
        font=("Arial", 22, "bold"),
        bg=WARNA_BACKGROUND,
        fg=WARNA_UTAMA
    ).pack(anchor="w", padx=35, pady=(35, 5))


    # Area kartu informasi dashboard
    area_kartu = tk.Frame(
        area_konten,
        bg=WARNA_BACKGROUND
    )
    area_kartu.pack(
        fill="x",
        padx=35,
        pady=25
    )

    # Kartu Materi Pembelajaran
    kartu_materi = tk.Frame(
        area_kartu,
        bg="white",
        highlightbackground="#DCE5F0",
        highlightthickness=1
    )
    kartu_materi.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(0, 10),
        ipady=20
    )

    tk.Label(
        kartu_materi,
        text="📚",
        font=("Arial", 25),
        bg="white"
    ).pack(pady=(12, 0))

    tk.Label(
        kartu_materi,
        text="MATERI",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#52657D"
    ).pack(pady=(15, 5))

    tk.Label(
        kartu_materi,
        text=f"{len(DATA_MATERI)} Materi",
        font=("Arial", 19, "bold"),
        bg="white",
        fg=WARNA_UTAMA
    ).pack(pady=(0, 15))

    # Kartu Kuis
    kartu_kuis = tk.Frame(
        area_kartu,
        bg="white",
        highlightbackground="#DCE5F0",
        highlightthickness=1
    )
    kartu_kuis.pack(
        side="left",
        fill="both",
        expand=True,
        padx=10,
        ipady=20
    )

    # Ikon kartu kuis
    tk.Label(
        kartu_kuis,
        text="✏️",
        font=("Arial", 25),
        bg="white"
    ).pack(pady=(12, 0))

    tk.Label(
        kartu_kuis,
        text="LATIHAN",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#52657D"
    ).pack(pady=(15, 5))

    tk.Label(
        kartu_kuis,
        text="Latihan Pemrograman",
        font=("Arial", 19, "bold"),
        bg="white",
        fg=WARNA_UTAMA
    ).pack(pady=(0, 15))

    # Kartu Progres Belajar
    kartu_progres = tk.Frame(
        area_kartu,
        bg="white",
        highlightbackground="#DCE5F0",
        highlightthickness=1
    )
    kartu_progres.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(10, 0),
        ipady=20
    )

    # Ikon kartu progres
    tk.Label(
        kartu_progres,
        text="📊",
        font=("Arial", 25),
        bg="white"
    ).pack(pady=(12, 0))

    tk.Label(
        kartu_progres,
        text="PROGRES",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#52657D"
    ).pack(pady=(15, 5))

    tk.Label(
        kartu_progres,
        text="Pantau Kemajuan",
        font=("Arial", 19, "bold"),
        bg="white",
        fg=WARNA_UTAMA
    ).pack(pady=(0, 15))

    # Area informasi aktivitas belajar
    area_informasi = tk.Frame(
        area_konten,
        bg="white",
        highlightbackground="#DCE5F0",
        highlightthickness=1
    )
    area_informasi.pack(
        fill="x",
        padx=35,
        pady=(5, 20)
    )

    # Judul informasi aktivitas
    tk.Label(
        area_informasi,
        text="AKTIVITAS PEMBELAJARAN",
        font=("Arial", 13, "bold"),
        bg="white",
        fg=WARNA_UTAMA
    ).pack(anchor="w", padx=20, pady=(15, 8))

    # Deskripsi aktivitas
    tk.Label(
        area_informasi,
        text="Mulai perjalanan belajarmu dengan mempelajari materi Python, "
             "mengerjakan kuis, dan melihat perkembangan nilai.",
        font=("Arial", 10),
        bg="white",
        fg="#52657D",
        wraplength=650,
        justify="left"
    ).pack(anchor="w", padx=20, pady=(0, 15))

    # Area tombol akses cepats
    area_tombol_akses = tk.Frame(
        area_informasi,
        bg="white"
    )
    area_tombol_akses.pack(
        anchor="w",
        padx=20,
        pady=(0, 18)
    )

    # Tombol menuju materi pembelajaran
    tk.Button(
        area_tombol_akses,
        text="BUKA MATERI",
        font=("Arial", 10, "bold"),
        bg=WARNA_UTAMA,
        fg="white",
        activebackground="#2563A6",
        activeforeground="white",
        relief="flat",
        padx=18,
        pady=10,
        cursor="hand2",
        command=buka_materi
    ).pack(side="left", padx=(0, 10))

    # Tombol menuju kuis
    tk.Button(
        area_tombol_akses,
        text="MULAI KUIS",
        font=("Arial", 10, "bold"),
        bg="#E8F0FA",
        fg=WARNA_UTAMA,
        activebackground="#D5E4F5",
        activeforeground=WARNA_UTAMA,
        relief="flat",
        padx=18,
        pady=10,
        cursor="hand2",
        command=buka_kuis
    ).pack(side="left")

    # Daftar menu navigasi
    daftar_menu = [
        ("MATERI PEMBELAJARAN", buka_materi),
        ("KUIS", buka_kuis),
        ("TENTANG APLIKASI", buka_tentang),
        ("PROFIL PENGGUNA", buka_profil_pengguna),
        ("RIWAYAT NILAI", buka_riwayat_nilai),
        ("STATISTIK NILAI", buka_statistik_nilai),
        ("GRAFIK PERKEMBANGAN NILAI", buka_grafik_nilai),
        ("RINGKASAN PROGRES BELAJAR", buka_ringkasan_progres),
        ("KELUAR", keluar_aplikasi)
    ]

    for teks, fungsi in daftar_menu:
        tk.Button(
            sidebar,
            text=teks,
            font=("Arial", 9, "bold"),
            bg=WARNA_UTAMA,
            fg="white",
            activebackground="#2563A6",
            activeforeground="white",
            relief="flat",
            anchor="w",
            padx=18,
            pady=12,
            command=fungsi
        ).pack(fill="x", padx=10, pady=3)

    return jendela


if __name__ == "__main__":
    aplikasi = buat_jendela_utama()
    aplikasi.mainloop()
