
pengeluaran = []

def tampilkan_menu():
    print("\n=== APLIKASI PENGHITUNG PENGELUARAN HARIAN ===")
    print("1. Tambah Pengeluaran")
    print("2. Lihat Daftar Pengeluaran")
    print("3. Hitung Total Pengeluaran")
    print("4. Hapus Semua Data")
    print("5. Keluar")

def tambah_pengeluaran():
    deskripsi = input("Masukkan keterangan pengeluaran: ")
    try:
        jumlah = float(input("Masukkan jumlah pengeluaran (Rp): "))
        pengeluaran.append({"deskripsi": deskripsi, "jumlah": jumlah})
        print(" Data pengeluaran berhasil ditambahkan!")
    except ValueError:
        print(" Input tidak valid, harap masukkan angka untuk jumlah!")

def lihat_pengeluaran():
    if not pengeluaran:
        print("Belum ada data pengeluaran.")
    else:
        print("\n=== DAFTAR PENGELUARAN ===")
        for i, item in enumerate(pengeluaran, 1):
            print(f"{i}. {item['deskripsi']} - Rp{item['jumlah']:.2f}")

def hitung_total():
    total = sum(item["jumlah"] for item in pengeluaran)
    print(f"\n Total pengeluaran hari ini: Rp{total:.2f}")

def hapus_data():
    konfirmasi = input("Apakah Anda yakin ingin menghapus semua data? (y/n): ")
    if konfirmasi.lower() == "y":
        pengeluaran.clear()
        print("🗑️ Semua data telah dihapus.")
    else:
        print("Dibatalkan.")

# Program utama
while True:
    tampilkan_menu()
    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        tambah_pengeluaran()
    elif pilihan == "2":
        lihat_pengeluaran()
    elif pilihan == "3":
        hitung_total()
    elif pilihan == "4":
        hapus_data()
    elif pilihan == "5":
        print("Terima kasih telah menggunakan aplikasi ini. 👋")
        break
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")