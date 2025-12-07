admin_user = "admin"
admin_pass = "12345"


wisata = {
    1: {
        "nama": "pantai indah",
        "lokasi": "lumajang",
        "tiket_dewasa": 20000,
        "tiket_anak": 10000,
        "parkir_motor": 2000,
        "parkir_mobil": 5000,
        "parkir_bus": 10000
    },
    2: {
        "nama": "air terjun tumpak sewu",
        "lokasi": "lumajang",
        "tiket_dewasa": 25000,
        "tiket_anak": 15000,
        "parkir_motor": 2000,
        "parkir_mobil": 5000,
        "parkir_bus": 10000
    },
    3: {
        "nama": "air terjun pelangi",
        "lokasi": "malang",
        "tiket_dewasa": 25000,
        "tiket_anak": 12000,
        "parkir_motor": 2000,
        "parkir_mobil": 5000,
        "parkir_bus": 10000
    },
    4: {
        "nama": "gunung bromo",
        "lokasi": "malang",
        "tiket_dewasa": 60000,
        "tiket_anak": 40000,
        "parkir_motor": 5000,
        "parkir_mobil": 10000,
        "parkir_bus": 20000
    },
    5: {
        "nama": "parangtritis",
        "lokasi": "bantul",
        "tiket_dewasa": 30000,
        "tiket_anak": 15000,
        "parkir_motor": 2000,
        "parkir_mobil": 5000,
        "parkir_bus": 10000
    },
    6: {
        "nama": "becici peak",
        "lokasi": "bantul",
        "tiket_dewasa": 10000,
        "tiket_anak": 5000,
        "parkir_motor": 2000,
        "parkir_mobil": 5000,
        "parkir_bus": 10000
    }
}

laporan_pendapatan = []

def input_angka(pesan):
    while True:
        nilai = input(pesan)
        if nilai.isdigit():
            return int(nilai)
        print("!! Input harus berupa angka, coba lagi!\n")

def validasi_tanggal(tanggal):
    if len(tanggal) != 10:
        return False
    if tanggal[2] != '-' or tanggal[5] != '-':
        return False

    hari, bulan, tahun = tanggal.split("-")

    if not (hari.isdigit() and bulan.isdigit() and tahun.isdigit()):
        return False

    hari = int(hari)
    bulan = int(bulan)
    tahun = int(tahun)

    if hari < 1 or hari > 31:
        return False
    if bulan < 1 or bulan > 12:
        return False
    if tahun < 1900 or tahun > 2100:
        return False

    return True

def login():
    print("=== LOGIN ADMIN SISTEM PARIWISATA ===")
    for percobaan in range(3):
        user = input("Masukkan username: ")
        pwd = input("Masukkan password: ")

        if user == admin_user and pwd == admin_pass:
            print(">> Login berhasil!\n")
            return True

        print("!! Username atau password salah!\n")

    print("!! Terlalu banyak percobaan gagal. Program keluar.")
    return False

def tampilkan_wisata():
    print("\n=== DAFTAR TEMPAT WISATA ===")
    if not wisata:
        print("Belum ada data wisata.")
        return

    print(f"{'ID':<4} {'Nama Wisata':<25} {'Lokasi':<12} {'Dewasa':<10} {'Anak':<10} {'Motor':<10} {'Mobil':<10} {'Bus':<10}")
    print("-" * 95)

    for wid, data in wisata.items():
        print(
            f"{wid:<4} "
            f"{data['nama']:<25} "
            f"{data['lokasi']:<12} "
            f"{data['tiket_dewasa']:<10} "
            f"{data['tiket_anak']:<10} "
            f"{data['parkir_motor']:<10} "
            f"{data['parkir_mobil']:<10} "
            f"{data['parkir_bus']:<10}"
        )

def tambah_wisata():
    print("\n=== TAMBAH WISATA ===")

    wid = max(wisata.keys()) + 1

    nama = input("Nama tempat wisata: ")
    lokasi = input("Lokasi wisata: ")

    t_dewasa = input_angka("Harga tiket dewasa: ")
    t_anak = input_angka("Harga tiket anak-anak: ")

    parkir_motor = input_angka("Biaya parkir motor: ")
    parkir_mobil = input_angka("Biaya parkir mobil: ")
    parkir_bus = input_angka("Biaya parkir bus: ")

    wisata[wid] = {
        "nama": nama,
        "lokasi": lokasi,
        "tiket_dewasa": t_dewasa,
        "tiket_anak": t_anak,
        "parkir_motor": parkir_motor,
        "parkir_mobil": parkir_mobil,
        "parkir_bus": parkir_bus
    }

    print(f">> Wisata berhasil ditambahkan dengan ID {wid}!")

def ubah_wisata():
    tampilkan_wisata()
    print("\n=== UBAH DATA WISATA ===")
    wid = input("Masukkan ID wisata: ")

    if not wid.isdigit() or int(wid) not in wisata:
        print("!! ID wisata tidak ditemukan.")
        return

    wid = int(wid)

    nama = input("Masukkan nama wisata baru: ")
    lokasi = input("Lokasi baru: ")

    t_dewasa = input_angka("Tiket dewasa baru: ")
    t_anak = input_angka("Tiket anak-anak baru: ")

    parkir_motor = input_angka("Biaya parkir motor baru: ")
    parkir_mobil = input_angka("Biaya parkir mobil baru: ")
    parkir_bus = input_angka("Biaya parkir bus baru: ")

    wisata[wid] = {
        "nama": nama,
        "lokasi": lokasi,
        "tiket_dewasa": t_dewasa,
        "tiket_anak": t_anak,
        "parkir_motor": parkir_motor,
        "parkir_mobil": parkir_mobil,
        "parkir_bus": parkir_bus
    }

    print(">> Data berhasil diperbarui!")

def hapus_wisata():
    tampilkan_wisata()
    print("\n=== HAPUS WISATA BERDASARKAN ID ===")
    wid = input("Masukkan ID wisata yang akan dihapus: ")

    if not wid.isdigit() or int(wid) not in wisata:
        print("!! ID wisata tidak ditemukan.")
        return

    wid = int(wid)
    nama_wisata = wisata[wid]["nama"]

    del wisata[wid]

    print(f">> Wisata '{nama_wisata}' dengan ID {wid} berhasil dihapus!")

def pemesanan_wisata():
    print("\n=== PEMESANAN WISATA ===")

    nama_pemesan = input("Masukkan nama pemesan: ")

    while True:
        tanggal = input("Masukkan tanggal pemesanan (DD-MM-YYYY): ")
        if validasi_tanggal(tanggal):
            break
        print("Format tanggal salah!! gunakan format DD-MM-YYYY")

    tampilkan_wisata()
    pilihan = input("\nMasukkan ID wisata: ")

    if not pilihan.isdigit() or int(pilihan) not in wisata:
        print("!! Wisata tidak ditemukan.")
        return

    pilihan = int(pilihan)

    dewasa = input_angka("Jumlah pengunjung dewasa: ")
    anak = input_angka("Jumlah pengunjung anak-anak: ")

    print("\nJenis parkir:")
    print("1. Motor")
    print("2. Mobil")
    print("3. Bus")

    jenis = input("Pilih jenis parkir (1/2/3): ")

    if jenis == "1":
        biaya_parkir = wisata[pilihan]["parkir_motor"]
        jenis_parkir = "Motor"
    elif jenis == "2":
        biaya_parkir = wisata[pilihan]["parkir_mobil"]
        jenis_parkir = "Mobil"
    elif jenis == "3":
        biaya_parkir = wisata[pilihan]["parkir_bus"]
        jenis_parkir = "Bus"
    else:
        print("Jenis parkir tidak valid!")
        return

    data = wisata[pilihan]
    biaya_dewasa = data["tiket_dewasa"] * dewasa
    biaya_anak = data["tiket_anak"] * anak

    total = biaya_dewasa + biaya_anak + biaya_parkir

    print("\nMetode Pembayaran:")
    print("1. CASH (Lunas)")
    print("2. DP 50% (Bayar DP)")

    bayar = input("Pilih metode pembayaran (1/2): ")

    dp = 0
    sisa = 0

    if bayar == "2":
        dp = int(total * 0.50)
        sisa = total - dp
        metode = "DP 50%"
    else:
        metode = "CASH"

    no_hp_admin = "081234567890"
    no_rek_admin = "BRI - 123456789012345"

    laporan_pendapatan.append((nama_pemesan, data["nama"], tanggal, total))

    print("\n=========== STRUK PEMBAYARAN ===========")
    print(f"Nama Pemesan : {nama_pemesan}")
    print(f"Tanggal Pesan : {tanggal}")
    print(f"Tempat Wisata : {data['nama']}")
    print(f"Dewasa        : {dewasa} x {data['tiket_dewasa']} = {biaya_dewasa}")
    print(f"Anak-anak     : {anak} x {data['tiket_anak']} = {biaya_anak}")
    print(f"Parkir ({jenis_parkir}) : {biaya_parkir}")
    print("---------------------------------------")
    print(f"TOTAL BAYAR   : {total}")

    if bayar == "1":
        print("Metode Bayar  : CASH (LUNAS)")
        print("STATUS        : PEMBAYARAN LUNAS")
    else:
        print("Metode Bayar  : DP 50%")
        print(f"DP (50%)      : {dp}")
        print(f"Sisa Bayar    : {sisa}")
        print("STATUS        : BELUM LUNAS (DP 50%)")

    print("---------------------------------------")
    print(f"No HP Admin  : {no_hp_admin}")
    print(f"Rekening Adm : {no_rek_admin}")
    print("=======================================\n")

def rekomendasi_wisata():
    print("\n=== MENU REKOMENDASI WISATA ===")
    print("1. Rekomendasi berdasarkan budget")
    print("2. Rekomendasi berdasarkan lokasi")
    pilihan = input("Pilih menu (1/2): ")

    if pilihan == "1":
        print("\n=== REKOMENDASI BERDASARKAN BUDGET ===")
        budget = input_angka("Masukkan budget Anda: ")
        ditemukan = False

        print("\nWisata yang sesuai budget:")
        for wid, data in wisata.items():
            biaya_minimal = data["tiket_dewasa"] + data["parkir_motor"]
            if biaya_minimal <= budget:
                print(f"- {data['nama']} (Lokasi: {data['lokasi']} | Minimal: {biaya_minimal})")
                ditemukan = True

        if not ditemukan:
            print("!! Tidak ada wisata yang sesuai budget.")

    elif pilihan == "2":
        print("\n=== REKOMENDASI BERDASARKAN LOKASI ===")
        lokasi_cari = input("Masukkan lokasi: ").lower()

        ditemukan = False
        print("\nWisata pada lokasi tersebut:")
        for wid, data in wisata.items():
            if data["lokasi"].lower() == lokasi_cari:
                print(f"- {data['nama']} | Tiket Dewasa: {data['tiket_dewasa']} | Tiket Anak: {data['tiket_anak']}")
                ditemukan = True

        if not ditemukan:
            print("!! Tidak ada wisata pada lokasi tersebut.")

def tampilkan_laporan():
    print("\n=========== LAPORAN PEMESANAN WISATA ===========")

    if not laporan_pendapatan:
        print("Belum ada transaksi pemesanan.")
        return

    total_semua = 0
    for idx, (pemesan, wisata_nama, tanggal, total) in enumerate(laporan_pendapatan, start=1):
        print(
            f"{idx}. tanggal: {tanggal} | Pemesan: {pemesan} | Wisata: {wisata_nama} | Total Bayar: {total}"
        )
        total_semua += total

    print("-----------------------------------------------")
    print(f"TOTAL SELURUH PENDAPATAN : {total_semua}")
    print("================================================")

def menu():
    while True:
        print("\n====================================")
        print("     SISTEM ADMIN PARIWISATA        ")
        print("====================================")
        print("1. Tampilkan Tempat Wisata")
        print("2. Tambah Wisata")
        print("3. Ubah Wisata")
        print("4. Hapus Wisata")
        print("5. Pemesanan Wisata")
        print("6. Rekomendasi Wisata")
        print("7. Laporan Pendapatan")
        print("8. Keluar")
        print("====================================")

        pilihan = input("Masukkan pilihan: ")

        if pilihan == "1":
            tampilkan_wisata()
        elif pilihan == "2":
            tambah_wisata()
        elif pilihan == "3":
            ubah_wisata()
        elif pilihan == "4":
            hapus_wisata()
        elif pilihan == "5":
            pemesanan_wisata()
        elif pilihan == "6":
            rekomendasi_wisata()
        elif pilihan == "7":
            tampilkan_laporan()
        elif pilihan == "8":
            print("Terima kasih telah menggunakan sistem ini!")
            break
        else:
            print("Pilihan tidak valid!")

if login():
    print("\n=============================================================")
    print("      SELAMAT DATANG DI REKOMENDASI DESTINASI PARIWISATA")
    print("===============================================================")
    tampilkan_wisata()
    menu()