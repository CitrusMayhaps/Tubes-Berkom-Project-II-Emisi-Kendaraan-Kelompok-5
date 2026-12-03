# Program Pengujian Emisi
# Mendata kendaraan, menjadwalkan dan mengevaluasi hasil uji emisi, serta merekap hasil pengujian kendaraan ITB

# Anggota Kelompok 5:
# 19626097 Fatima Azzahra
# 19626205 Christianus Arkazora Setyawan
# 16526145 Nararya Zahid Fakhriadi
# 16526181 Muhammad Faiz Alfarizi

# PROGRAM SISTEM INFORMASI PENGUJIAN EMISI KENDARAAN ITB

# KAMUS GLOBAL
# FILE_KENDARAAN         : string           - nama file csv tempat menyimpan data kendaraan
# FILE_STANDAR           : string           - nama file csv tempat menyimpan standar emisi
# FILE_JADWAL            : string           - nama file csv tempat menyimpan jadwal pengujian
# FILE_HASIL             : string           - nama file csv tempat menyimpan hasil pengujian
# HEADER_KENDARAAN       : list of strings  - menyimpan nama kolom pada file data kendaraan
# HEADER_STANDAR         : list of strings  - menyimpan nama kolom pada file standar emisi
# HEADER_JADWAL          : list of strings  - menyimpan nama kolom pada file jadwal pengujian
# HEADER_HASIL           : list of strings  - menyimpan nama kolom pada file hasil pengujian
# pilihan                : string           - menyimpan menu yang dipilih pengguna pada menu utama

import csv

# Set up Database
FILE_KENDARAAN = "kendaraan.csv"
FILE_STANDAR = "standar_emisi.csv"
FILE_JADWAL = "jadwal.csv"
FILE_HASIL = "hasil_pengujian.csv"

HEADER_KENDARAAN = [
    "nomor_polisi", "nama_pemilik", "status_pemilik",
    "kategori", "bahan_bakar", "tahun_produksi",
    "jenis_mesin", "jbb_ton"
]

HEADER_STANDAR = [
    "kategori", "bahan_bakar", "tahun_min", "tahun_max",
    "jenis_mesin", "jbb_group", "co_max", "hc_max",
    "opasitas_max", "metode_uji"
]

HEADER_JADWAL = [
    "nomor_polisi", "tanggal_pengujian", "status_jadwal"
]

HEADER_HASIL = [
    "nomor_polisi", "tanggal_pengujian",
    "co", "hc", "opasitas", "status_kelulusan", "catatan"
]


# Fungsi csv
def buat_database():
    # Membuat file csv beserta header-nya jika file tersebut belum ada
    databases = [
        (FILE_KENDARAAN, HEADER_KENDARAAN),
        (FILE_STANDAR, HEADER_STANDAR),
        (FILE_JADWAL, HEADER_JADWAL),
        (FILE_HASIL, HEADER_HASIL)
    ]

    for nama_file, header in databases:
        try:
            # Mode "x" hanya berhasil jika file belum ada
            with open(nama_file, "x", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(header)
        except FileExistsError:
            pass


def baca_csv(nama_file):
    # Membaca seluruh isi file csv dan mengembalikannya sebagai list of dict (satu dict per baris)
    with open(nama_file, "r", newline="") as file:
        return list(csv.DictReader(file))


def tulis_csv(nama_file, header, data):
    # Menimpa seluruh isi file csv dengan header dan data (list of dict) yang baru
    with open(nama_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(data)


def tambah_csv(nama_file, header, data):
    # Menambahkan satu baris data (dict) di akhir file csv tanpa menghapus isi sebelumnya
    with open(nama_file, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writerow(data)


# Fungsi Input
def input_teks(pesan):
    # Menerima input teks dan memintanya kembali jika input kosong
    while True:
        nilai = input(pesan).strip()
        if nilai:
            return nilai
        print("Input tidak boleh kosong!")

def angka_valid(teks):
    """Memeriksa apakah teks merupakan bilangan desimal positif."""
    # Teks dianggap valid jika hanya berisi digit dengan paling banyak satu pemisah desimal (titik atau koma)
    teks = teks.strip().replace(",", ".")
    if not teks:
        return False
    if teks.count(".") > 1:
        return False
    bagian = teks.split(".")
    if len(bagian) == 2 and not bagian[1].isdigit():
        return False
    if not bagian[0].isdigit():
        return False
    return True

def input_angka(pesan, minimum=0, maksimum=None):
    # Menerima input angka desimal dan memintanya kembali jika bukan angka atau di luar batas minimum/maksimum
    while True:
        nilai = input(pesan).strip().replace(",", ".")
        if not angka_valid(nilai):
            print("Masukkan angka yang valid!")
            continue
        nilai = float(nilai)

        if nilai < minimum:
            print(f"Nilai minimal adalah {minimum}!")
            continue
        if maksimum is not None and nilai > maksimum:
            print(f"Nilai maksimal adalah {maksimum}!")
            continue

        return nilai


def input_tahun():
    # Menerima input tahun produksi (bilangan bulat 1900-2100) dan memintanya kembali jika tidak valid
    while True:
        try:
            tahun = int(input("Tahun produksi: "))
            if 1900 <= tahun <= 2100:
                return tahun
            print("Tahun tidak valid!")
        except ValueError:
            print("Masukkan tahun dalam bentuk angka!")


def input_tanggal(pesan):
    # Menerima input tanggal berformat YYYY-MM-DD dan memintanya kembali jika format atau tanggalnya tidak valid
    while True:
        tanggal = input(pesan).strip()
        bagian = tanggal.split("-")
        if len(bagian) == 3:
            try:
                tahun = int(bagian[0])
                bulan = int(bagian[1])
                hari = int(bagian[2])
                if tahun < 1900 or not 1 <= bulan <= 12:
                    raise
                # Jumlah hari tiap bulan, Februari menyesuaikan tahun kabisat
                jumlah_hari = [
                    31, # Januari
                    29 if tahun % 4 == 0 and (tahun % 100 != 0 or tahun % 400 == 0) else 28, # Februari
                    31, # Maret
                    30, # April
                    31, # Mei
                    30, # Juni
                    31, # Juli
                    31, # Agustus
                    30, # September
                    31, # Oktober
                    30, # November
                    31, # Desember
                ]
                if 1 <= hari <= jumlah_hari[bulan - 1]:
                    return tanggal
            except:
                pass
        print("Format tanggal salah! Gunakan YYYY-MM-DD.")


def pilih(pesan, pilihan):
    # Menampilkan daftar pilihan bernomor dan mengembalikan pilihan yang dipilih pengguna, 
    # meminta ulang jika nomor yang dimasukkan tidak valid
    while True:
        print(pesan)
        for i, opsi in enumerate(pilihan, 1):
            print(f"{i}. {opsi}")
        try:
            nomor = int(input("Pilih: "))
            if 1 <= nomor <= len(pilihan):
                return pilihan[nomor - 1]
        except:
            pass
        print("Pilihan tidak valid!\n")


# Pendataan Kendaraan
def cari_kendaraan(nomor_polisi):
    # Mencari kendaraan berdasarkan nomor polisi (tidak peka huruf besar/kecil),
    # mengembalikan data kendaraan atau None jika tidak ditemukan
    kendaraan = baca_csv(FILE_KENDARAAN)
    for data in kendaraan:
        if data["nomor_polisi"].upper() == nomor_polisi.upper():
            return data
    return None


def tampilkan_kendaraan(data):
    # Mengoutput informasi lengkap sebuah kendaraan, kolom yang kosong ditampilkan sebagai "-"
    print("\n========== INFORMASI KENDARAAN ==========")

    for kolom, label in [
        ("nomor_polisi", "Nomor Polisi"),
        ("nama_pemilik", "Nama Pemilik"),
        ("status_pemilik", "Status Pemilik"),
        ("kategori", "Kategori"),
        ("bahan_bakar", "Bahan Bakar"),
        ("tahun_produksi", "Tahun Produksi"),
        ("jenis_mesin", "Jenis Mesin"),
        ("jbb_ton", "JBB (ton)")
    ]:
        print(f"{label:<18}: {data[kolom] or '-'}")

    print("=========================================")


def pendataan_kendaraan():
    # Program meminta nomor polisi, lalu menampilkan data jika kendaraan sudah terdaftar.
    # Jika belum, program meminta data kendaraan, menyimpannya, dan membuat jadwal pengujiannya.
    print("\n========== PENDATAAN KENDARAAN ==========")

    nomor = input_teks("Nomor polisi: ").upper()

    # Cek apakah kendaraan sudah terdaftar
    data = cari_kendaraan(nomor)

    if data is not None:
        print("Kendaraan sudah terdaftar!")
        tampilkan_kendaraan(data)
        return data

    # Input data kendaraan baru
    nama = input_teks("Nama pemilik/pengelola: ")
    status = pilih(
        "Status pemilik:",
        ["Mahasiswa ITB", "Dosen ITB", "Karyawan ITB", "Umum"]
    )
    kategori = pilih(
        "Kategori kendaraan:",
        ["M", "N", "O", "L"]
    )
    bahan_bakar = pilih(
        "Jenis bahan bakar:",
        ["Bensin", "Diesel"]
    )
    tahun = input_tahun()
    jenis_mesin = ""
    jbb = ""

    # Jenis mesin hanya ditanyakan untuk sepeda motor (kategori L) berbahan bakar bensin
    if kategori == "L":
        if bahan_bakar == "Diesel":
            print("Kategori L diesel belum memiliki standar dalam tabel.")
        else:
            # Sepeda motor produksi sebelum 2010 dibedakan 2 langkah/4 langkah, setelahnya berlaku untuk semua
            if tahun < 2010:
                jenis_mesin = pilih(
                    "Jenis mesin sepeda motor:",
                    ["2 langkah", "4 langkah"]
                )
            else:
                jenis_mesin = "SEMUA"

    # JBB (Jumlah Berat yang Diperbolehkan) hanya ditanyakan untuk kendaraan diesel kategori M, N, dan O
    if kategori in ["M", "N", "O"] and bahan_bakar == "Diesel":
        jbb = input_angka("JBB (ton): ", 0.01)

    data = {
        "nomor_polisi": nomor,
        "nama_pemilik": nama,
        "status_pemilik": status,
        "kategori": kategori,
        "bahan_bakar": bahan_bakar,
        "tahun_produksi": str(tahun),
        "jenis_mesin": jenis_mesin,
        "jbb_ton": str(jbb) if jbb != "" else ""
    }

    # Menyimpan data kendaraan ke database
    tambah_csv(FILE_KENDARAAN, HEADER_KENDARAAN, data)
    print("Data kendaraan berhasil disimpan!")

    # Membuat jadwal pengujian untuk kendaraan yang baru didaftarkan
    tanggal = input_tanggal(
        "Jadwal pengujian (YYYY-MM-DD): "
    )

    tambah_csv(
        FILE_JADWAL,
        HEADER_JADWAL,
        {
            "nomor_polisi": nomor,
            "tanggal_pengujian": tanggal,
            "status_jadwal": "Belum Dilaksanakan"
        }
    )

    tampilkan_kendaraan(data)

    return data


# Menentukan Kelompok JBB
def kelompok_jbb(jbb):
    # Mengembalikan kelompok JBB kendaraan: "MAKS_3_5" jika JBB <= 3,5 ton, selain itu "LEBIH_3_5"
    if jbb <= 3.5:
        return "MAKS_3_5"

    return "LEBIH_3_5"


# Mencari Standar Emisi
def cari_standar(data):
    # Mencari aturan standar emisi yang sesuai dengan kategori, bahan bakar, tahun produksi, 
    # kelompok JBB, dan jenis mesin kendaraan. Mengembalikan aturan tersebut atau None jika tidak ditemukan.
    standar = baca_csv(FILE_STANDAR)
    kategori = data["kategori"]
    bahan_bakar = data["bahan_bakar"]
    tahun = int(data["tahun_produksi"])
    mesin = data["jenis_mesin"]

    # Kelompok JBB hanya berlaku untuk kendaraan diesel
    if bahan_bakar == "Diesel":
        if not data["jbb_ton"]:
            return None
        jbb = kelompok_jbb(float(data["jbb_ton"]))
    else:
        jbb = "TIDAK_BERLAKU"

    # Iterasi setiap aturan sampai ditemukan yang cocok dengan data kendaraan
    for aturan in standar:
        if (
            aturan["kategori"] == kategori
            and aturan["bahan_bakar"] == bahan_bakar
            and int(aturan["tahun_min"]) <= tahun <= int(aturan["tahun_max"])
            and aturan["jbb_group"] == jbb
        ):
            # Jenis mesin pada aturan bernilai "SEMUA" atau harus sama dengan mesin kendaraan
            mesin_standar = aturan["jenis_mesin"]
            if mesin_standar == "SEMUA" or mesin_standar == mesin:
                return aturan
            
    return None


# Evaluasi Emisi
def evaluasi_emisi(data, co, hc, opasitas):
    # Membandingkan hasil pengukuran dengan batas standar emisi. Mengembalikan tuple 
    # (status kelulusan, catatan batas standar, metode uji).
    # Kendaraan bensin dievaluasi dari CO dan HC (metode Idle), kendaraan diesel dari opasitas.
    standar = cari_standar(data)
    if standar is None:
        return (
            "BELUM DAPAT DIEVALUASI",
            "Standar emisi yang sesuai tidak ditemukan.",
            "-"
        )

    metode = standar["metode_uji"]
    if metode == "Idle":
        # Evaluasi berdasarkan batas CO dan HC, keduanya harus terpenuhi untuk lulus
        if standar["co_max"] == "" or standar["hc_max"] == "":
            return (
                "BELUM DAPAT DIEVALUASI",
                "Standar CO atau HC tidak lengkap.",
                metode
            )

        batas_co = float(standar["co_max"])
        batas_hc = float(standar["hc_max"])

        if co <= batas_co and hc <= batas_hc:
            status = "LULUS"
        else:
            status = "TIDAK LULUS"
        catatan = (
            f"Batas CO: {batas_co}%, "
            f"Batas HC: {batas_hc} ppm"
        )

    else:
        # Evaluasi berdasarkan batas opasitas
        if standar["opasitas_max"] == "":
            return (
                "BELUM DAPAT DIEVALUASI",
                "Standar opasitas tidak lengkap.",
                metode
            )

        batas = float(standar["opasitas_max"])

        if opasitas <= batas:
            status = "LULUS"
        else:
            status = "TIDAK LULUS"

        catatan = f"Batas opasitas: {batas}% HSU"

    return status, catatan, metode


# Menguji Emisi
def pengujian_emisi():
    # Program meminta nomor polisi dan tanggal pengujian, menerima hasil pengukuran emisi sesuai 
    # bahan bakar kendaraan, mengevaluasinya, menyimpan hasilnya, memperbarui status jadwal, 
    # lalu menampilkan hasil pengujian.
    print("\n========== PENGUJIAN EMISI ==========")
    nomor = input_teks("Nomor polisi: ").upper()
    data = cari_kendaraan(nomor)

    # Jika kendaraan belum terdaftar, pengguna ditawari untuk mendaftarkannya terlebih dahulu
    if data is None:
        print("Kendaraan belum terdaftar.")
        jawaban = pilih(
            "Daftarkan kendaraan?",
            ["Ya", "Tidak"]
        )
        if jawaban == "Tidak":
            return
        data = pendataan_kendaraan()

    tampilkan_kendaraan(data)
    tanggal = input_tanggal(
        "Tanggal pengujian (YYYY-MM-DD): "
    )

    co = None
    hc = None
    opasitas = None

    # Input hasil pengukuran, bensin: CO dan HC (Idle), diesel: opasitas (akselerasi bebas)
    if data["bahan_bakar"] == "Bensin":
        print("\nMetode pengujian: Kondisi diam (Idle)")
        print("Masukkan hasil pengukuran CO dan HC.")
        co = input_angka("CO (%): ")
        hc = input_angka("HC (ppm): ")
    elif data["bahan_bakar"] == "Diesel":
        print("\nMetode pengujian: Akselerasi bebas")
        print("Masukkan hasil pengukuran opasitas.")
        opasitas = input_angka("Opasitas (% HSU): ", 0, 100)

    # Evaluasi hasil pengukuran terhadap standar emisi
    status, catatan, metode = evaluasi_emisi(
        data, co, hc, opasitas
    )

    # Menyimpan hasil pengujian
    hasil = {
        "nomor_polisi": nomor,
        "tanggal_pengujian": tanggal,
        "co": "" if co is None else str(co),
        "hc": "" if hc is None else str(hc),
        "opasitas": "" if opasitas is None else str(opasitas),
        "status_kelulusan": status,
        "catatan": catatan
    }
    tambah_csv(FILE_HASIL, HEADER_HASIL, hasil)

    # Memperbarui jadwal yang sesuai
    # Jadwal pertama dengan nomor polisi dan tanggal yang sama yang belum dilaksanakan diubah menjadi selesai
    jadwal = baca_csv(FILE_JADWAL)

    for item in jadwal:
        if (
            item["nomor_polisi"].upper() == nomor
            and item["tanggal_pengujian"] == tanggal
            and item["status_jadwal"] == "Belum Dilaksanakan"
        ):
            item["status_jadwal"] = "Selesai"
            break

    tulis_csv(FILE_JADWAL, HEADER_JADWAL, jadwal)

    # Menampilkan hasil
    print("\n========== HASIL PENGUJIAN ==========")
    print("Nomor Polisi :", nomor)
    print("Tanggal      :", tanggal)
    print("Metode Uji   :", metode)
    if co is not None:
        print("CO           :", co, "%")
        print("HC           :", hc, "ppm")
    if opasitas is not None:
        print("Opasitas     :", opasitas, "% HSU")
    print("Status       :", status)
    print("Catatan      :", catatan)
    print("=====================================")

# Penjadwalan Pengujian
def tampilkan_jadwal():
    # Mengoutput seluruh jadwal pengujian beserta nama pemilik kendaraannya
    print("\n========== JADWAL PENGUJIAN ==========")
    jadwal = baca_csv(FILE_JADWAL)
    if not jadwal:
        print("Belum ada jadwal pengujian.")
        return
    for item in jadwal:
        data = cari_kendaraan(item["nomor_polisi"])
        print("-------------------------------------")
        print("Nomor Polisi :", item["nomor_polisi"])
        print("Pemilik      :", data["nama_pemilik"] if data else "-")
        print("Tanggal      :", item["tanggal_pengujian"])
        print("Status       :", item["status_jadwal"])

# Riwayat Pengujian
def tampilkan_riwayat():
    # Program meminta nomor polisi, lalu menampilkan informasi kendaraan dan 
    # seluruh riwayat hasil pengujiannya
    print("\n========== RIWAYAT PENGUJIAN ==========")
    nomor = input_teks("Nomor polisi: ").upper()
    data = cari_kendaraan(nomor)
    if data is None:
        print("Kendaraan tidak ditemukan!")
        return
    tampilkan_kendaraan(data)
    hasil = baca_csv(FILE_HASIL)
    ditemukan = False   # Menandai apakah ada riwayat pengujian untuk kendaraan ini
    for item in hasil:
        if item["nomor_polisi"].upper() == nomor:
            ditemukan = True
            print("-------------------------------------")
            print("Tanggal  :", item["tanggal_pengujian"])
            print("CO       :", item["co"] or "-")
            print("HC       :", item["hc"] or "-")
            print("Opasitas :", item["opasitas"] or "-")
            print("Status   :", item["status_kelulusan"])
            print("Catatan  :", item["catatan"])
    if not ditemukan:
        print("Belum ada riwayat pengujian.")

# Rekapitulasi hasil pengujian
def rekapitulasi():
    # Menghitung dan mengoutput jumlah pengujian yang lulus, tidak lulus, dan belum dapat dievaluasi,
    # serta persentase kelulusan
    hasil = baca_csv(FILE_HASIL)

    lulus = 0
    tidak_lulus = 0
    belum = 0

    # Hitung jumlah pengujian berdasarkan status kelulusan
    for item in hasil:
        if item["status_kelulusan"] == "LULUS":
            lulus += 1
        elif item["status_kelulusan"] == "TIDAK LULUS":
            tidak_lulus += 1
        else:
            belum += 1

    total = len(hasil)

    print("\n========== REKAPITULASI ==========")
    print("Total Pengujian       :", total)
    print("Lulus                 :", lulus)
    print("Tidak Lulus           :", tidak_lulus)
    print("Belum Dievaluasi      :", belum)

    if total > 0:
        print(f"Persentase Lulus      : {lulus / total * 100:.2f}%")

    print("==================================")


# ALGORITMA

# Program Utama
# Menyiapkan file database jika belum ada
buat_database()

# Program Mulai
# Program menampilkan menu utama dan menjalankan fitur yang dipilih pengguna 
# sampai pengguna memilih untuk keluar.
while True:
    print("\n")
    print("=" * 48)
    print("     SISTEM INFORMASI PENGUJIAN EMISI")
    print("             KENDARAAN ITB")
    print("=" * 48)

    print("1. Pendataan Kendaraan")
    print("2. Pengujian Emisi")
    print("3. Jadwal Pengujian")
    print("4. Riwayat Pengujian")
    print("5. Rekapitulasi Hasil")
    print("0. Keluar")

    print("=" * 48)

    pilihan = input("Pilih menu: ")

    # Memanggil fitur sesuai menu yang dipilih
    if pilihan == "1":
        pendataan_kendaraan()
    elif pilihan == "2":
        pengujian_emisi()
    elif pilihan == "3":
        tampilkan_jadwal()
    elif pilihan == "4":
        tampilkan_riwayat()
    elif pilihan == "5":
        rekapitulasi()
    elif pilihan == "0":
        print("\nTerima kasih telah menggunakan program!")
        break
    else:
        print("\nPilihan tidak valid!")
    input("\nTekan ENTER untuk kembali ke menu utama...")