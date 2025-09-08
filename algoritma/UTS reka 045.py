# KASUS PERTAMA

from collections import deque

class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = deque()
    
    def enqueue(self, student):
        if len(self.queue) < self.capacity:
            self.queue.append(student)
            print(f"{student} berhasil mendaftar.")
        else:
            print(f"Queue penuh! {student} tidak dapat mendaftar.")
    
    def dequeue(self):
        if self.queue:
            student = self.queue.popleft()
            print(f"{student} telah diproses.")
        else:
            print("Queue kosong! Tidak ada mahasiswa yang dapat diproses.")
    
    def display(self):
        print("Kondisi Queue saat ini:", list(self.queue))

queue = Queue(capacity=5)

# Mahasiswa yang daftar
students = ['A', 'B', 'C', 'D', 'E']

# Proses
for student in students:
    queue.enqueue(student)

# Proses pendaftaran yang berhasil
queue.dequeue()  #A
queue.dequeue()  #B


queue.enqueue('F')
queue.enqueue('G')
queue.display()
queue.enqueue('H')  

