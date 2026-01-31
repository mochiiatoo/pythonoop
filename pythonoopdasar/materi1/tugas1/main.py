# Struktur data utama
data = []

def tambah_data():
    id_data = int(input("Masukkan ID: "))
    nama = input("Masukkan Nama: ")
    kelas = input("Masukkan Kelas: ")

    item = {
        "id": id_data,
        "nama": nama,
        "kelas": kelas
    }

    data.append(item)
    print("Data berhasil ditambahkan.")

def tampil_data():
    if len(data) == 0:
        print("Data masih kosong.")
    else:
        print("\nDaftar Data:")
        for i, item in enumerate(data):
            print(f"{i}. ID: {item['id']} | Nama: {item['nama']} | Kelas: {item['kelas']}")

def ubah_data():
    tampil_data()
    if len(data) > 0:
        index = int(input("Masukkan index data yang ingin diubah: "))
        if index < len(data):
            data[index]["nama"] = input("Masukkan nama baru: ")
            data[index]["kelas"] = input("Masukkan kelas baru: ")
            print("Data berhasil diubah.")
        else:
            print("Index tidak valid.")

def hapus_data():
    tampil_data()
    if len(data) > 0:
        index = int(input("Masukkan index data yang ingin dihapus: "))
        if index < len(data):
            data.pop(index)
            print("Data berhasil dihapus.")
        else:
            print("Index tidak valid.")

# Program utama
while True:
    print("\n=== MENU ===")
    print("1. Tambah data")
    print("2. Tampilkan data")
    print("3. Ubah data")
    print("4. Hapus data")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_data()
    elif pilihan == "2":
        tampil_data()
    elif pilihan == "3":
        ubah_data()
    elif pilihan == "4":
        hapus_data()
    elif pilihan == "0":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid.")
