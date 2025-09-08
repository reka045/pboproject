class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)  # Menambahkan item ke belakang antrian

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)  # Menghapus dan mengembalikan item dari depan antrian
        else:
            return None  # Jika antrian kosong

    def peek(self):
        if not self.is_empty():
            return self.items[0]  # Mengembalikan item di depan antrian tanpa menghapusnya
        else:
            return None  # Jika antrian kosong

    def size(self):
        return len(self.items)  # Mengembalikan jumlah elemen dalam antrian

# Contoh penggunaan
queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)

print(queue.dequeue())  # Output: 1
print(queue.peek())     # Output: 2
print(queue.size())     # Output: 2