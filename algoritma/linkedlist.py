# Kelas node untuk merepresentasikan setiap elemen (simpul) dalam linked list
class node:
    def _init_(self, data):
        self.data = data      # Menyimpan data dari node
        self.next = None      # Pointer ke node berikutnya, default-nya None

# Kelas LinkedList untuk operasi-operasi pada linked list
class LinkedList:
    def _init_(self):
        self.head = None      # Inisialisasi linked list kosong (head = None)

    # Fungsi untuk menambahkan node di awal linked list
    def tambah_awal(self, data):
        new_node = node(data)         # Buat node baru dengan data yang diberikan
        new_node.next = self.head     # Node baru menunjuk ke head lama
        self.head = new_node          # Head diperbarui ke node baru

    # Fungsi untuk menambahkan node di akhir linked list
    def tambah_akhir(self, data):
        new_node = node(data)         # Buat node baru
        if self.head is None:         # Jika list kosong, node baru jadi head
            self.head = new_node 
            return
        last = self.head              # Mulai dari head
        while last.next:             # Loop sampai node terakhir
            last = last.next         # Pindah ke node berikutnya
        last.next = new_node         # Node terakhir sekarang menunjuk ke node baru

    # Fungsi untuk menghapus node pertama (awal) dari linked list
    def hapus_awal(self):
        if self.head is None:                  # Jika list kosong
            print('list kosong')                  
            return
        self.head = self.head.next             # Head dipindah ke node berikutnya

    # Fungsi untuk menghapus node terakhir (akhir) dari linked list
    def hapus_akhir(self):
        if self.head is None:                  # Jika list kosong
            print('list kosong')
            return
        if self.head.next is None:             # Jika hanya ada satu node
            self.head = None                   # Hapus node tersebut
            return
        temp = self.head                       # Mulai dari head
        while temp.next.next:                  # Loop sampai node sebelum terakhir
            temp = temp.next
        temp.next = None                       # Putuskan node terakhir

    # Fungsi untuk menampilkan semua data dalam linked list
    def tampilkan(self):
        temp = self.head                       # Mulai dari head
        while temp:                            # Selama masih ada node
            print(temp.data, end=' ')          # Cetak data node
            temp = temp.next                   # Pindah ke node berikutnya
        print('\n')                            # Cetak baris baru setelah selesai

# Bagian utama program
if __name__ == "_main_":
    llist = LinkedList()                       # Buat objek linked list

    # Tambahkan data ke awal linked list (urutan akan terbalik)
    llist.tambah_awal("got")
    llist.tambah_awal("tikus")
    llist.tambah_awal("mengejar")
    llist.tambah_awal("kucing")

    # Tambahkan data ke akhir linked list
    llist.tambah_akhir("besar")

    # Tampilkan isi linked list sebelum penghapusan
    print("Linked list sebelum dihapus:")
    llist.tampilkan()

    # Hapus node pertama dan terakhir
    llist.hapus_awal()
    llist.hapus_akhir()
    # Tampilkan isi linked list setelah penghapusan
    print("Linked list setelah dihapus:")
    llist.tampilkan()