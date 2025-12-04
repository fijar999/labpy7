class DaftarNilaiMahasiswa:
    def __init__(self):

        self.data = {}

    def tambah(self):
        nama = input("Masukkan nama: ")
        nim = input("Masukkan NIM: ")
        nilai = float(input("Masukkan nilai: "))
        self.data[nama] = {"NIM": nim, "Nilai": nilai}
        print(f"Data {nama} berhasil ditambahkan!\n")

    def tampilkan(self):
        if not self.data:
            print("Belum ada data yang tersimpan.\n")
        else:
            print("Daftar Nilai Mahasiswa:")
            print("="*40)
            for nama, info in self.data.items():
                print(f"Nama  : {nama}")
                print(f"NIM   : {info['NIM']}")
                print(f"Nilai : {info['Nilai']}\n")

    def hapus(self, nama):
        if nama in self.data:
            del self.data[nama]
            print(f"Data {nama} berhasil dihapus!\n")
        else:
            print(f"Data dengan nama '{nama}' tidak ditemukan.\n")

    def ubah(self, nama):
        if nama in self.data:
            print(f"Data lama: {self.data[nama]}")
            nim = input("Masukkan NIM baru: ")
            nilai = float(input("Masukkan nilai baru: "))
            self.data[nama] = {"NIM": nim, "Nilai": nilai}
            print(f"Data {nama} berhasil diubah!\n")
        else:
            print(f"Data dengan nama '{nama}' tidak ditemukan.\n")


# Program utama
daftar = DaftarNilaiMahasiswa()

while True:
    print("Menu:")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Hapus Data")
    print("4. Ubah Data")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        daftar.tambah()
    elif pilihan == "2":
        daftar.tampilkan()
    elif pilihan == "3":
        nama = input("Masukkan nama yang akan dihapus: ")
        daftar.hapus(nama)
    elif pilihan == "4":
        nama = input("Masukkan nama yang akan diubah: ")
        daftar.ubah(nama)
    elif pilihan == "5":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid, silakan coba lagi.\n")
