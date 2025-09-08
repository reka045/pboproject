# Class Buku: merepresentasikan data buku
class Buku:
    def __init__(self, judul, penulis, tahun):  # Konstruktor Buku
        self.judul = judul          # Simpan judul buku
        self.penulis = penulis      # Simpan nama penulis buku
        self.tahun = tahun          # Simpan tahun terbit buku
        self.tersedia = True        # Status ketersediaan buku, default True (tersedia)

    def info_buku(self):  # Method untuk mengembalikan informasi buku
        if self.tersedia:
            status = "Tersedia"
        else:
            status = "Dipinjam"
        return f"{self.judul} oleh {self.penulis} ({self.tahun}) - {status}"  # Format string info


# Class Anggota: kelas dasar anggota perpustakaan
class Anggota:
    def __init__(self, nama, id_pengguna):  # Konstruktor Anggota
        self.nama = nama                  # Simpan nama anggota
        self.id_pengguna = id_pengguna    # Simpan ID unik anggota

    def info(self):  # Method mengembalikan info anggota
        return f"{self.nama} (ID: {self.id_pengguna})"  # Format string info


# Class Mahasiswa: turunan dari Anggota
class Mahasiswa(Anggota):
    def __init__(self, nama, id_pengguna, jurusan):  # Konstruktor Mahasiswa
        super().__init__(nama, id_pengguna)  # Panggil konstruktor kelas induk
        self.jurusan = jurusan               # Simpan jurusan mahasiswa

    def info(self):  # Override method info untuk tambah jurusan
        return f"Mahasiswa: {super().info()} | Jurusan: {self.jurusan}"  # Format string


# Class Dosen: turunan dari Anggota
class Dosen(Anggota):
    def __init__(self, nama, id_pengguna, fakultas):  # Konstruktor Dosen
        super().__init__(nama, id_pengguna)  # Panggil konstruktor kelas induk
        self.fakultas = fakultas             # Simpan fakultas dosen

    def info(self):  # Override method info untuk tambah fakultas
        return f"Dosen: {super().info()} | Fakultas: {self.fakultas}"  # Format string


# Class Peminjaman: untuk mengelola peminjaman buku (menggunakan enkapsulasi)
class Peminjaman:
    def __init__(self, anggota):  # Konstruktor Peminjaman
        self.__anggota = anggota         # Simpan objek anggota (private)
        self.__buku_dipinjam = []        # Simpan list buku yang dipinjam (private)

    def pinjam_buku(self, buku):  # Method untuk meminjam buku
        if buku.tersedia:           # Cek apakah buku tersedia
            self.__buku_dipinjam.append(buku)  # Tambah buku ke list peminjaman
            buku.tersedia = False              # Ubah status buku jadi tidak tersedia
            print(f"{self.__anggota.nama} meminjam buku: {buku.info_buku()}")  # Info peminjaman
        else:
            print(f"Buku '{buku.judul}' sedang dipinjam dan tidak tersedia.")  # Info gagal pinjam

    def kembalikan_buku(self, buku):  # Method untuk mengembalikan buku
        if buku in self.__buku_dipinjam:  # Cek apakah buku benar dipinjam anggota ini
            buku.tersedia = True           # Ubah status buku jadi tersedia
            self.__buku_dipinjam.remove(buku)  # Hapus buku dari list peminjaman
            print(f"{self.__anggota.nama} mengembalikan buku: {buku.info_buku()}")  # Info pengembalian
        else:
            print(f"{self.__anggota.nama} tidak sedang meminjam buku tersebut.")  # Info gagal

    def daftar_pinjaman(self):  # Method untuk menampilkan daftar buku yang dipinjam
        print(f"\n📚 Data Peminjaman:\n{self.__anggota.info()}")  # Tampilkan info anggota
        if not self.__buku_dipinjam:  # Cek apakah ada buku dipinjam
            print("Belum meminjam buku.")  # Jika tidak ada, tampilkan pesan
        else:
            for buku in self.__buku_dipinjam:  # Loop semua buku dipinjam
                print(f" - {buku.info_buku()}")  # Tampilkan info buku


# Membuat objek Buku
b1 = Buku("Filosofi Teras", "Henry Manampiring", 2018)   # Buku 1
b2 = Buku("Atomic Habits", "James Clear", 2019)         # Buku 2

# Membuat objek Mahasiswa dan Dosen
mhs = Mahasiswa("Joko", "M123", "Teknik Informatika")   # Mahasiswa
dsn = Dosen("Bu Sari", "D456", "Fakultas Teknik")       # Dosen

# Membuat objek peminjaman untuk mahasiswa
pinjam_mhs = Peminjaman(mhs)           # Membuat objek peminjaman untuk mahasiswa
pinjam_mhs.pinjam_buku(b1)             # Mahasiswa meminjam buku 1
pinjam_mhs.daftar_pinjaman()           # Tampilkan daftar buku yang dipinjam mahasiswa

# Mahasiswa kembalikan buku
pinjam_mhs.kembalikan_buku(b1)         # Mahasiswa mengembalikan buku 1
pinjam_mhs.daftar_pinjaman()           # Tampilkan status peminjaman setelah pengembalian

# Membuat objek peminjaman untuk dosen
pinjam_dsn = Peminjaman(dsn)           # Membuat objek peminjaman untuk dosen
pinjam_dsn.pinjam_buku(b2)             # Dosen meminjam buku 2
pinjam_dsn.daftar_pinjaman()           # Tampilkan daftar buku yang dipinjam dosen

# Coba dosen kembalikan buku
pinjam_dsn.kembalikan_buku(b2)         # Dosen mengembalikan buku 2
pinjam_dsn.daftar_pinjaman()           # Tampilkan status setelah pengembalian
