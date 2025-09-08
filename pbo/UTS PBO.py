class Mahasiswa:
    def __init__(self, nama, nim,prodi):
        self.nama = nama # self pemanggilan instan
        self.nim = nim
        self.prodi = prodi

    def perkenalan(self):
        print(f"Halo,perkenalkan nama saya {self.nama} dengan NIM {self.nim} prodi {self.prodi}")

# Membuat objek dari class Mahasiswa
mhs1 = Mahasiswa("Reka","0045", "TI")
mhs1.perkenalan()


###suara hewan dengan fungsi
class Hewan:
    def bersuara(self):
        pass #jika pass dihapus maka akan error krn dia pemanggil dari class hewan

class Anjing(Hewan):
    def bersuara(self):
        return "Guguk!" #return pemanggil self unutk hewan suara

class Kucing(Hewan):
    def bersuara(self):
        return "Meong!"

# Menggunakan polimorfisme
hewan1 = Anjing()
hewan2 = Kucing()
print(hewan1.bersuara())  # Output: Guguk!
print(hewan2.bersuara())  # Output: Meong!