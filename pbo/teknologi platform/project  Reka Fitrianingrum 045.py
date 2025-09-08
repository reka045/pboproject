class Mahasiswa:
    def __init__(self, nama, nim, jurusan):
         # Inisialisasi atribut mahasiswa
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

def tampilkan_tabel(mahasiswa_list):
    # Tentukan lebar kolom
    lebar_nama = max(len("Nama"), max(len(m.nama) for m in mahasiswa_list))
    lebar_nim = max(len("NIM"), max(len(m.nim) for m in mahasiswa_list))
    lebar_jurusan = max(len("Jurusan"), max(len(m.jurusan) for m in mahasiswa_list))

    # Fungsi cetak garis pemisah tabel
    def cetak_garis():
        print("+" + "-" * (lebar_nama + 2) + "+" + "-" * (lebar_nim + 2) + "+" + "-" * (lebar_jurusan + 2) + "+")

    # Header tabel
    cetak_garis()
    print(f"| {'Nama'.ljust(lebar_nama)} | {'NIM'.ljust(lebar_nim)} | {'Jurusan'.ljust(lebar_jurusan)} |")
    cetak_garis()

    # Isi tabel
    for m in mahasiswa_list:
        print(f"| {m.nama.ljust(lebar_nama)} | {m.nim.ljust(lebar_nim)} | {m.jurusan.ljust(lebar_jurusan)} |")

    cetak_garis()

# Data mahasiswa
daftar_mahasiswa = [
    Mahasiswa("Maulana", "xxxx", "Ekonomi Bisnin"),
    Mahasiswa("Reka", "xxxx", "Teknologi Informasi"),
    Mahasiswa("Nisa", "xxxx", "HKI")
]

# Tampilkan tabel
tampilkan_tabel(daftar_mahasiswa)

