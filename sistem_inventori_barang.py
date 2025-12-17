import csv

FILE_NAME = 'invertori.csv'
def tambah_barang():    
    kode = input("Kode Barang: ")
    nama = input("Nama Barang: ")
    jumlah = int(input("Jumlah Barang: "))
    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([kode, nama, jumlah])

print('Data barang berhasil ditambahkan.\n')

def tampil_barang():
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            print(f"{'Kode':<10}{'Nama':<20}{'Jumlah':<10}")
            print('-' * 40)
            for row in reader:
                kode, nama, jumlah = row
                print(f"{kode:<10}{nama:<20}{jumlah:<10}")
    except FileNotFoundError:            
        print("File inventori tidak ditemukan.\n")

def update_stok():
    kode = input("Masukkan Kode Barang yang akan diupdate: ")
    ditemukan = False
    baris_baru = []
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == kode:
                    ditemukan = True
                    nama_baru = input("Nama Barang baru: ")
                    jumlah_baru = int(input("Jumlah Barang baru: "))
                    baris_baru.append([kode, nama_baru, jumlah_baru])
                else:
                    baris_baru.append(row)
        if ditemukan:
            with open(FILE_NAME, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(baris_baru)
            print('Data barang berhasil diupdate.\n')
        else:
            print("Barang dengan kode tersebut tidak ditemukan.\n")
    except FileNotFoundError:
        print("File inventori tidak ditemukan.\n")

def cari_barang():
    kode = input("Masukkan Kode Barang yang dicari: ")
    ditemukan = False
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == kode:
                    ditemukan = True
                    print(f"Barang ditemukan: Kode: {row[0]}, Nama: {row[1]}, Jumlah: {row[2]}\n")
                    break
        if not ditemukan:
            print("Barang dengan kode tersebut tidak ditemukan.\n")
    except FileNotFoundError:
        print("File inventori tidak ditemukan.\n")

def menu():
    while True:
        print("Sistem Inventori Barang")
        print("1. Tambah Barang")
        print("2. Tampilkan Barang")
        print("3. Update Stok Barang")
        print("4. Cari Barang")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ")
        if pilihan == '1':
            tambah_barang()
        elif pilihan == '2':
            tampil_barang()
        elif pilihan == '3':
            update_stok()
        elif pilihan == '4':
            cari_barang()
        elif pilihan == '5':
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.\n")

menu()