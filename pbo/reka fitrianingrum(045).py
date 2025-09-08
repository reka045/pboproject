# Kelas induk
class Kendaraan:
    def __init__(self, merek, tahun):
        self.merek = merek
        self.tahun = tahun
        self.__biaya_servis = 0  # Encapsulation: atribut disembunyikan (private)

    def get_biaya_servis(self):
        return self.__biaya_servis

    def set_biaya_servis(self, biaya):
        if biaya >= 0:
            self.__biaya_servis = biaya
        else:
            print("Biaya tidak valid.")

    def servis(self):  # Polimorfisme: akan di-override oleh child class
        print("Servis umum kendaraan")

# Subclass untuk Motor
class Motor(Kendaraan):
    def __init__(self, merek, tahun, tipe_motor):
        super().__init__(merek, tahun)  # Inheritance: memanggil konstruktor induk
        self.tipe_motor = tipe_motor

    def servis(self):  # Polimorfisme: method ini override dari induk
        self.set_biaya_servis(100_000)  # Biaya servis khusus motor
        print(f"Servis motor {self.merek} ({self.tipe_motor})")
        print(f"Biaya servis: Rp{self.get_biaya_servis():,}")

# Subclass untuk Mobil
class Mobil(Kendaraan):
    def __init__(self, merek, tahun, tipe_mobil):
        super().__init__(merek, tahun)
        self.tipe_mobil = tipe_mobil

    def servis(self):  # Polimorfisme: override method servis()
        self.set_biaya_servis(300_000)  # Biaya servis khusus mobil
        print(f"Servis mobil {self.merek} ({self.tipe_mobil})")
        print(f"Biaya servis: Rp{self.get_biaya_servis():,}")

# Penggunaan (main program)
def main():
    # Membuat objek motor dan mobil
    motor1 = Motor("Honda", 2020, "Bebek")
    mobil1 = Mobil("Toyota", 2021, "SUV")
    motor2 = Motor("Yamaha", 2022, "Sport")

    # Daftar kendaraan
    kendaraan_list = [motor1, mobil1, motor2]

    # Polimorfisme dalam aksi: setiap objek menjalankan servis() dengan cara masing-masing
    for kendaraan in kendaraan_list:
        kendaraan.servis()
        print("----------------------------------------")

# Menjalankan program utama
if __name__ == "__main__":
    main()