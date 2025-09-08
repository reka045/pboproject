

class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)  # Menambahkan item ke atas stack

    def pop(self):
        if not self.is_empty():
            return self.items.pop()  # Menghapus dan mengembalikan item teratas
        else:
            return None  # Jika stack kosong

    def peek(self):
        if not self.is_empty():
            return self.items[-1]  # Mengembalikan item teratas tanpa menghapusnya
        else:
            return None  # Jika stack kosong

    def size(self):
        return len(self.items)  # Mengembalikan jumlah elemen dalam stack

# Contoh penggunaan
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)

print(stack.pop())  # Output: 3
print(stack.peek())  # Output: 2
print(stack.size())  # Output: 2