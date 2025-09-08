# Class Buku: merepresentasikan data buku
class Buku:
    def _init_(self, judul, penulis, tahun):
        self.judul = judul          # Menyimpan judul buku
        self.penulis = penulis      # Menyimpan nama penulis
        self.tahun = tahun          # Menyimpan tahun terbit

    # Method untuk menampilkan informasi buku
    def info_buku(self):
        return f"{self.judul} oleh {self.penulis} ({self.tahun})"

# Class Anggota: kelas dasar untuk semua anggota perpustakaan
class Anggota:
    def _init_(self, nama, id_pengguna):
        self.nama = nama                # Nama anggota
        self.id_pengguna = id_pengguna  # ID unik anggota

    # Method untuk mencetak nama dan ID
    def panggil(self):
        print(f"Nama: {self.nama} \nID: {self.id_pengguna}")

    # Method untuk mengembalikan informasi anggota
    def info(self):
        return f"{self.nama} (ID: {self.id_pengguna})"

# Class Mahasiswa: turunan dari Anggota
class Mahasiswa(Anggota):
    def _init_(self, nama, id_pengguna, jurusan):
        super()._init_(nama, id_pengguna)  # Memanggil constructor dari kelas induk
        self.jurusan = jurusan               # Jurusan mahasiswa

    # Override method info untuk menambahkan jurusan
    def info(self):
        return f"Mahasiswa: {super().info()} | Jurusan: {self.jurusan}"

# Class Dosen: turunan dari Anggota
class Dosen(Anggota):
    def _init_(self, nama, id_pengguna, fakultas):
        super()._init_(nama, id_pengguna)  # Memanggil constructor dari kelas induk
        self.fakultas = fakultas             # Fakultas dosen

    # Override method info untuk menambahkan fakultas
    def info(self):
        return f"Dosen: {super().info()} | Fakultas: {self.fakultas}"

# Class Peminjaman: menangani proses peminjaman buku (menggunakan enkapsulasi)
class Peminjaman:
    def _init_(self, anggota):
        self.__anggota = anggota        # Menyimpan objek anggota (private)
        self.__buku_dipinjam = []       # Daftar buku yang dipinjam (private)

    # Method untuk meminjam buku dan menambahkannya ke daftar
    def pinjam_buku(self, buku):
        self.__buku_dipinjam.append(buku)
        print(f"{self.__anggota.nama} meminjam buku: {buku.info_buku()}")

    # Method getter untuk mendapatkan data anggota
    def get_anggota(self): #get untuk memanggil 
        return self.__anggota

    # Method getter untuk mendapatkan daftar buku yang dipinjam
    def get_buku_dipinjam(self):#get untuk memanggil 
        return self.__buku_dipinjam

    # Method untuk menampilkan semua buku yang dipinjam oleh anggota
    def daftar_pinjaman(self):
        print(f"\nData Peminjaman:\n{self.__anggota.info()}")
        if not self.__buku_dipinjam:
            print("Belum meminjam buku.")
        else:
            for buku in self.__buku_dipinjam:
                print(f" - {buku.info_buku()}")

# Membuat objek Buku
b1 = Buku("Filosofi Teras", "Henry Manampiring", 2018)
b2 = Buku("Atomic Habits", "James Clear", 2019)

# Membuat objek Mahasiswa dan Dosen
mhs = Mahasiswa("joko", "M123", "Teknik Informatika")
dsn = Dosen("Bu Sari", "D456", "Fakultas Teknik")

# Membuat objek peminjaman untuk Mahasiswa dan meminjamkan buku
pinjam1 = Peminjaman(mhs)
pinjam1.pinjam_buku(b1)
pinjam1.daftar_pinjaman()  # Menampilkan daftar buku yang dipinjam oleh mahasiswa

# Membuat objek peminjaman untuk Dosen dan meminjamkan buku
pinjam2 = Peminjaman(dsn)
pinjam2.pinjam_buku(b2)
pinjam2.daftar_pinjaman()  # Menampilkan daftar buku yang dipinjam oleh dosen
# Class Buku: merepresentasikan data buku
class Buku:
    def _init_(self, judul, penulis, tahun):
        self.judul = judul          # Menyimpan judul buku
        self.penulis = penulis      # Menyimpan nama penulis
        self.tahun = tahun          # Menyimpan tahun terbit

    # Method untuk menampilkan informasi buku
    def info_buku(self):
        return f"{self.judul} oleh {self.penulis} ({self.tahun})"

# Class Anggota: kelas dasar untuk semua anggota perpustakaan
class Anggota:
    def _init_(self, nama, id_pengguna):
        self.nama = nama                # Nama anggota
        self.id_pengguna = id_pengguna  # ID unik anggota

    # Method untuk mencetak nama dan ID
    def panggil(self):
        print(f"Nama: {self.nama} \nID: {self.id_pengguna}")

    # Method untuk mengembalikan informasi anggota
    def info(self):
        return f"{self.nama} (ID: {self.id_pengguna})"

# Class Mahasiswa: turunan dari Anggota
class Mahasiswa(Anggota):
    def _init_(self, nama, id_pengguna, jurusan):
        super()._init_(nama, id_pengguna)  # Memanggil constructor dari kelas induk
        self.jurusan = jurusan               # Jurusan mahasiswa

    # Override method info untuk menambahkan jurusan
    def info(self):
        return f"Mahasiswa: {super().info()} | Jurusan: {self.jurusan}"

# Class Dosen: turunan dari Anggota
class Dosen(Anggota):
    def _init_(self, nama, id_pengguna, fakultas):
        super()._init_(nama, id_pengguna)  # Memanggil constructor dari kelas induk
        self.fakultas = fakultas             # Fakultas dosen

    # Override method info untuk menambahkan fakultas
    def info(self):
        return f"Dosen: {super().info()} | Fakultas: {self.fakultas}"

# Class Peminjaman: menangani proses peminjaman buku (menggunakan enkapsulasi)
class Peminjaman:
    def _init_(self, anggota):
        self.__anggota = anggota        # Menyimpan objek anggota (private)
        self.__buku_dipinjam = []       # Daftar buku yang dipinjam (private)

    # Method untuk meminjam buku dan menambahkannya ke daftar
    def pinjam_buku(self, buku):
        self.__buku_dipinjam.append(buku)
        print(f"{self.__anggota.nama} meminjam buku: {buku.info_buku()}")

    # Method getter (mengambil data yang di enkapsulsi)untuk mendapatkan data anggota
    def get_anggota(self):
        return self.__anggota
    
    # Method getter untuk mendapatkan daftar buku yang dipinjam
    def get_buku_dipinjam(self):
        return self.__buku_dipinjam

    # Method untuk menampilkan semua buku yang dipinjam oleh anggota
    def daftar_pinjaman(self):
        print(f"\nData Peminjaman:\n{self.__anggota.info()}")
        if not self.__buku_dipinjam:
            print("Belum meminjam buku.")
        else:
            for buku in self.__buku_dipinjam:
                print(f" - {buku.info_buku()}")

# Membuat objek Buku
b1 = Buku("Filosofi Teras", "Henry Manampiring", 2018)
b2 = Buku("Atomic Habits", "James Clear", 2019)

# Membuat objek Mahasiswa dan Dosen
mhs = Mahasiswa("joko", "M123", "Teknik Informatika")
dsn = Dosen("Bu Sari", "D456", "Fakultas Teknik")

# Membuat objek peminjaman untuk Mahasiswa dan meminjamkan buku
pinjam1 = Peminjaman(mhs)
pinjam1.pinjam_buku(b1)
pinjam1.daftar_pinjaman()  # Menampilkan daftar buku yang dipinjam oleh mahasiswa

# Membuat objek peminjaman untuk Dosen dan meminjamkan buku
pinjam2 = Peminjaman(dsn)
pinjam2.pinjam_buku(b2)
pinjam2.daftar_pinjaman()  # Menampilkan daftar buku yang dipinjam oleh dosen



# getter biasanya untuk menjaga enkapsulasi
#"set" bagaimana memasukkanm data 
# Enkapsulasi = bagaimana pengguna membatasi/menyembunyikan sebuah data
#polimorfisme adalah warisan 


#ngantuk ya allalh kapan selesainya cafekkk kaliii matakuuuu ini 
