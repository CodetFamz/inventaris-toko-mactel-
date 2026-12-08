# ==========================================
#  SISTEM INVENTARIS TOKO MACTEL
#  Toko Alat Wifi / Internet
# ==========================================

from datetime import datetime

barang = [
    ["Splitter", 20, 10000],
    ["BOX ODP", 15, 12000],
    ["Adaptor 12V", 10, 15000],
    ["Kabel 1 Core 1000m", 10, 1000000],
    ["Router", 12, 250000],
    ["ONT", 8, 350000],
]

# Riwayat sekarang dipisah jadi 2
riwayat_masuk = []   # buat yang dibeli / barang masuk
riwayat_keluar = []  # buat yang terjual / barang keluar

def tampil_barang():
    print("\n--- DAFTAR BARANG ---")
    for i, (nama, stok, harga) in enumerate(barang, start=1):
        if stok == 0:
            status = "habis"
        elif stok <= 5:
            status = "menipis"
        else:
            status = "Aman"
        print(f"{i}. {nama} | Stok: {stok} | Harga: Rp{harga:,} | {status}")

def pilih_barang():
    tampil_barang()
    try:
        nomor = int(input("Pilih nomor barang: ")) - 1
        if 0 <= nomor < len(barang):
            return nomor
        print("Nomor tidak tersedia!")
    except ValueError:
        print("Masukkan angka")
    return None

def barang_masuk():
    print("\n--- BARANG MASUK (DIBELI) ---")
    nomor = pilih_barang()
    if nomor is None:
        return
    try:
        jumlah = int(input("Jumlah masuk: "))
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            return
        nama = barang[nomor][0]
        barang[nomor][1] += jumlah
        riwayat_masuk.append(f"{nama} +{jumlah} | Stok sekarang: {barang[nomor][1]}")
        print(f"Berhasil! Stok {nama} sekarang: {barang[nomor][1]}")
    except ValueError:
        print("Jumlah harus berupa angka!")

def barang_keluar():
    print("\n--- BARANG TERJUAL ---")
    nomor = pilih_barang()
    if nomor is None:
        return
    try:
        jumlah = int(input("Jumlah terjual: "))
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            return
        nama, stok, harga = barang[nomor]
        if jumlah > stok:
            print(f"Stok tidak cukup! Sisa stok {nama}: {stok}")
            return
        barang[nomor][1] -= jumlah
        total = jumlah * harga
        riwayat_keluar.append(f"{nama} -{jumlah} | Total: Rp{total:,} | Sisa: {barang[nomor][1]}")
        print(f"Terjual! Total: Rp{total:,}")
        print(f"Sisa stok {nama}: {barang[nomor][1]}")
    except ValueError:
        print("Jumlah harus berupa angka!")

def tambah_barang_baru():
    print("\n--- TAMBAH BARANG BARU ---")
    nama = input("Nama barang baru: ").strip()
    if not nama:
        print("Nama tidak boleh kosong!")
        return
    for item in barang:
        if item[0].lower() == nama.lower():
            print("Barang sudah ada! Pakai menu Barang Masuk saja.")
            return
    try:
        stok = int(input("Stok awal: "))
        harga = int(input("Harga: "))
        barang.append([nama, stok, harga])
        riwayat_masuk.append(f"[BARU] {nama} | Stok: {stok} | Harga: Rp{harga:,}")
        print(f"{nama} berhasil ditambahkan!")
    except ValueError:
        print("Stok dan harga harus berupa angka!")

def cek_barang():
    print("\n--- CEK STOK BARANG ---")
    for nama, stok, harga in barang:
        if stok == 0:
            print(f"{nama}: HABIS! Segera restock!")
        elif stok <= 5:
            print(f"{nama}: MENIPIS! Sisa {stok}, segera beli lagi.")
        else:
            print(f"{nama}: AMAN, stok masih {stok} (banyak).")

def lihat_riwayat():
    print("\n--- RIWAYAT TRANSAKSI ---")
    print("\n[BARANG MASUK / DIBELI]:")
    if not riwayat_masuk:
        print("Belum ada barang masuk.")
    else:
        for r in riwayat_masuk:
            print(f"- {r}")

    print("\n[BARANG KELUAR / TERJUAL]:")
    if not riwayat_keluar:
        print("Belum ada barang keluar.")
    else:
        for r in riwayat_keluar:
            print(f"- {r}")

def buat_laporan():
    nama_file = "laporan_mactel.txt"
    tanggal = datetime.now().strftime("%d-%m-%Y %H:%M")

    with open(nama_file, "w") as file:
        file.write("================================\n")
        file.write("   LAPORAN TOKO MACTEL\n")
        file.write(f"   Tanggal: {tanggal}\n")
        file.write("================================\n\n")

        file.write("STOK BARANG:\n")
        for nama, stok, harga in barang:
            file.write(f"- {nama} | Stok: {stok} | Harga: Rp{harga:,}\n")

        # INI YANG DIPISAH
        file.write("\n--------------------------------\n")
        file.write("BARANG MASUK (YANG DIBELI):\n")
        file.write("--------------------------------\n")
        if not riwayat_masuk:
            file.write("Belum ada barang masuk.\n")
        else:
            for r in riwayat_masuk:
                file.write(f"- {r}\n")

        file.write("\n--------------------------------\n")
        file.write("BARANG KELUAR (YANG TERJUAL):\n")
        file.write("--------------------------------\n")
        if not riwayat_keluar:
            file.write("Belum ada barang keluar.\n")
        else:
            for r in riwayat_keluar:
                file.write(f"- {r}\n")

    print(f"Laporan berhasil dibuat! Cek file {nama_file}")

# ============ PROGRAM UTAMA ============
while True:
    print("\n===== TOKO MACTEL =====")
    print("1. Lihat Stok Barang")
    print("2. Barang Masuk")
    print("3. Barang terjual")
    print("4. Tambah Barang Baru")
    print("5. Riwayat Transaksi")
    print("6. Cek Barang")
    print("7. Buat Laporan")
    print("8. Keluar")
    pilihan = input("Pilih menu (1-8): ")

    if pilihan == "1":
        tampil_barang()
    elif pilihan == "2":
        barang_masuk()
    elif pilihan == "3":
        barang_keluar()
    elif pilihan == "4":
        tambah_barang_baru()
    elif pilihan == "5":
        lihat_riwayat()
    elif pilihan == "6":
        cek_barang()
    elif pilihan == "7":
        buat_laporan()
    elif pilihan == "8":
        print("Terima kasih! Program selesai.")
        break
    else:
        print("Pilihan tidak valid! Pilih 1-8 saja.")