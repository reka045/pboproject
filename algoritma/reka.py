# Mendefinisikan nilai M sebagai representasi ketidakadaan hubungan (infinity)
M = 1000
# Mendefinisikan ukuran matriks
N = 5

# Matriks Beban yang menyimpan bobot antara simpul
Beban = [
    [M, 1, 3, M, M],
    [M, M, 1, M, 5],
    [3, M, M, 2, M],
    [M, M, M, M, 1],
    [M, M, M, M, M]
]

# Matriks Jalur yang menunjukkan apakah ada sisi antara simpul
Jalur = [
    [0, 1, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 1, 0],
    [0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0]
]

# Matriks Rute yang menunjukkan apakah ada rute dari simpul i ke j
Rute = [
    [M, 0, 0, M, M],
    [M, M, 0, M, 0],
    [0, M, M, 0, M],
    [M, M, M, M, 0],
    [M, M, M, M, M]
]

# Fungsi untuk menampilkan matriks dengan judul
def tampil(matrix, title):
    print(f"{title} = ")
    for row in matrix:
        row_str = []  # List untuk menyimpan string dari elemen baris
        for val in row:
            # Jika nilai lebih besar atau sama dengan M, tampilkan 'M'
            if val >= M:
                row_str.append("M")
            else:
                row_str.append(str(val))  # Tambahkan nilai sebagai string
        # Gabungkan elemen baris menjadi satu string dan cetak
        print(" ".join(row_str))
    print()  # Cetak baris kosong setelah setiap matriks

# Fungsi utama untuk menjalankan program
def main():
    tampil(Beban, "Beban")  # Tampilkan matriks Beban
    tampil(Jalur, "Jalur")  # Tampilkan matriks Jalur
    tampil(Rute, "Rute")    # Tampilkan matriks Rute

# Memastikan bahwa fungsi main() dijalankan saat file dieksekusi
if __name__ == "__main__":
    main()




#PERCOBAAN KE DUA
# Mendefinisikan nilai M sebagai representasi ketidakadaan hubungan (infinity)
M = 1000
# Mendefinisikan ukuran matriks
N = 5

# Fungsi untuk menampilkan matriks dengan judul
def tampil(matrix, title):
    print(f"{title} = ")
    for row in matrix:
        row_str = []  # List untuk menyimpan string dari elemen baris
        for val in row:
            # Jika nilai lebih besar atau sama dengan M, tampilkan 'M'
            if val >= M:
                row_str.append("M")
            else:
                row_str.append(str(val))  # Tambahkan nilai sebagai string
        # Gabungkan elemen baris menjadi satu string dan cetak
        print(" ".join(row_str))
    print()  # Cetak baris kosong setelah setiap matriks

# Fungsi untuk menerapkan algoritma Warshall
def warshall(Q, P, R):
    for k in range(N):  # Iterasi untuk setiap simpul k
        for i in range(N):  # Iterasi untuk setiap simpul i
            for j in range(N):  # Iterasi untuk setiap simpul j
                # Memperbarui matriks P untuk transitive closure
                P[i][j] = P[i][j] or (P[i][k] and P[k][j])
                
                # Memperbarui matriks Q untuk jarak terpendek
                if (Q[i][k] + Q[k][j]) < Q[i][j]:
                    Q[i][j] = Q[i][k] + Q[k][j]
                    # Memperbarui matriks R untuk rute
                    if R[k][j] == 0:
                        R[i][j] = k + 1  # Menyimpan simpul k sebagai rute
                    else:
                        R[i][j] = R[k][j]  # Menyimpan rute dari simpul k

# Matriks Beban yang menyimpan bobot antara simpul
Beban = [
    [M, 1, 3, M, M],
    [M, M, 1, M, 5],
    [3, M, M, 2, M],
    [M, M, M, M, 1],
    [M, M, M, M, M]
]

# Matriks Jalur yang menunjukkan apakah ada sisi antara simpul
Jalur = [
    [0, 1, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 1, 0],
    [0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0]
]

# Matriks Rute yang menunjukkan apakah ada rute dari simpul i ke j
Rute = [
    [M, 0, 0, M, M],
    [M, M, 0, M, 0],
    [0, M, M, 0, M],
    [M, M, M, M, 0],
    [M, M, M, M, M]
]

# Menampilkan matriks awal
tampil(Beban, "Beban")
tampil(Jalur, "Jalur")
tampil(Rute, "Rute")

# Menerapkan algoritma Warshall
warshall(Beban, Jalur, Rute)

# Menampilkan matriks setelah algoritma Warshall diterapkan
print("Matriks setelah Algoritma Warshall : ")
tampil(Beban, "Beban")
tampil(Jalur, "Jalur")
tampil(Rute, "Rute")