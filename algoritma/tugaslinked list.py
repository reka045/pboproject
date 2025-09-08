# Kelas Node mewakili setiap elemen (simpul) dalam linked list
class Node:
    def __init__(self, data):
        self.data = data    # Menyimpan data
        self.next = None    # Menyimpan referensi ke node berikutnya

# Kelas LinkedList untuk mengelola operasi-operasi pada linked list
class LinkedList:
    def __init__(self):
        self.head = None  # Awalnya linked list kosong (tidak ada kepala)

    # Menambahkan node baru di awal linked list
    def tambah_awal(self, data):
        new_node = Node(data)   # Buat node baru
        new_node.next = self.head  # Node baru menunjuk ke head yang lama
        self.head = new_node    # Head sekarang menunjuk ke node baru

    # Menambahkan node baru di akhir linked list
    def tambah_akhir(self, data):
        new_node = Node(data)   # Buat node baru
        if self.head is None:   # Jika list kosong
            self.head = new_node
            return
        last = self.head
        while last.next:        # Telusuri sampai node terakhir
            last = last.next
        last.next = new_node    # Tambahkan node baru di akhir

    # Menghapus node pertama (awal)
    def hapus_awal(self):
        if self.head is None:   # Jika list kosong
            print('List kosong')
            return
        self.head = self.head.next  # Pindahkan head ke node berikutnya

    # Menghapus node terakhir (akhir)
    def hapus_akhir(self):
        if self.head is None:   # Jika list kosong
            print('List kosong')
            return
        if self.head.next is None:  # Jika hanya ada satu node
            self.head = None
            return
        temp = self.head
        while temp.next.next:   # Telusuri sampai sebelum node terakhir
            temp = temp.next
        temp.next = None        # Hapus node terakhir

    # Menampilkan semua elemen dalam linked list
    def tampilkan(self):
        temp = self.head
        while temp:
            print(temp.data, end=' ')  # Cetak data setiap node
            temp = temp.next
        print()  # Baris baru setelah selesai cetak

# Contoh penggunaan dari class LinkedList
if __name__ == "__main__":
    llist = LinkedList()
    
    # Tambahkan elemen di awal list
    llist.tambah_awal("got")
    llist.tambah_awal("tikus")
    llist.tambah_awal("mengejar")
    llist.tambah_awal("kucing")
    
    # Tambahkan elemen di akhir list
    llist.tambah_akhir("besar")

    # Cetak list sebelum penghapusan
    print("Linked list sebelum dihapus:")
    llist.tampilkan()

    # Hapus node pertama dan terakhir
    llist.hapus_awal()
    llist.hapus_akhir()

    # Cetak list setelah penghapusan
    print("Linked list setelah dihapus:")
    llist.tampilkan()
