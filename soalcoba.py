class Karyawan:
    def __init__(self, nama, jabatan, gaji: int):
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji

    def tampilkan_info(self):
        return f"Nama     : {self.nama}\nJabatan  : {self.jabatan}\nGaji     : {self.gaji}"

    def naikkan_gaji(self, tambah: int):
        self.gaji += tambah


try:
    nama = input("Isikan Nama : ")
    jabatan = input("Isikan Jabatan : ")
    gaji = int(input("Isikan Gaji : "))

    Karyawan1 = Karyawan(nama=nama, jabatan=jabatan, gaji=gaji)

    print("\nDATA KARYAWAN")
    print(Karyawan1.tampilkan_info())

    print("\nGAJI AWAL :", Karyawan1.gaji)
    Karyawan1.naikkan_gaji(200000)
    print("GAJI SETELAH DITAMBAH :", Karyawan1.gaji)

except ValueError:
    print("Nilai gaji harus berupa angka")
