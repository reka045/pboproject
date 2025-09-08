#SOAL 1#
# Binary Tree Traversal Implementation
# Program untuk mendemonstrasikan traversal inorder, preorder, dan postorder pada pohon biner

class Node:
    """
    Kelas untuk merepresentasikan node pada pohon biner
    Setiap node memiliki:
    - value: data yang disimpan dalam node
    - left: penunjuk ke anak kiri
    - right: penunjuk ke anak kanan
    """
    def __init__(self, value):
        self.value = value  # Inisialisasi nilai node sesuai input
        self.left = None    # Awalnya anak kiri diatur None (tidak ada)
        self.right = None   # Awalnya anak kanan diatur None (tidak ada)


class BinaryTree:
    """
    Kelas untuk merepresentasikan pohon biner
    Berisi metode traversal:
    - inorder_traversal
    - preorder_traversal
    - postorder_traversal
    """
    def __init__(self):
        self.root = None  # Inisialisasi pohon dengan root kosong
    
    def inorder_traversal(self, node, result=None):
        """
        Melakukan traversal inorder (Kiri - Root - Kanan)
        Argumen:
            node: node saat ini yang diproses
            result: list untuk menyimpan hasil traversal
        Return:
            List berisi nilai node sesuai urutan inorder
        """
        if result is None:  # Jika list hasil belum ada, buat baru
            result = []
        if node:  # Jika node tidak kosong (ada)
            self.inorder_traversal(node.left, result)  # Traversal subtree kiri dulu
            result.append(node.value)                   # Kunjungi node saat ini
            self.inorder_traversal(node.right, result) # Traversal subtree kanan
        return result
    
    def preorder_traversal(self, node, result=None):
        """
        Melakukan traversal preorder (Root - Kiri - Kanan)
        Argumen:
            node: node saat ini yang diproses
            result: list untuk menyimpan hasil traversal
        Return:
            List berisi nilai node sesuai urutan preorder
        """
        if result is None:
            result = []
        if node:
            result.append(node.value)                   # Kunjungi node saat ini dulu
            self.preorder_traversal(node.left, result) # Traversal subtree kiri
            self.preorder_traversal(node.right, result)# Traversal subtree kanan
        return result
    
    def postorder_traversal(self, node, result=None):
        """
        Melakukan traversal postorder (Kiri - Kanan - Root)
        Argumen:
            node: node saat ini yang diproses
            result: list untuk menyimpan hasil traversal
        Return:
            List berisi nilai node sesuai urutan postorder
        """
        if result is None:
            result = []
        if node:
            self.postorder_traversal(node.left, result)  # Traversal subtree kiri dulu
            self.postorder_traversal(node.right, result) # Traversal subtree kanan
            result.append(node.value)                     # Kunjungi node terakhir
        return result


def print_tree_structure():
    """
    Fungsi pembantu untuk menampilkan struktur pohon secara visual
    """
    print("""
        A   
       / \\
      B   C
     /   \\ 
    D     E
    """)


def main():
    """
    Fungsi utama untuk:
    1. Membuat pohon biner
    2. Melakukan traversal
    3. Menampilkan hasil traversal
    """
    # Membuat instance pohon biner
    tree = BinaryTree()
    
    # Membangun struktur pohon
    tree.root = Node('A')            # Node root dengan nilai 'A'
    tree.root.left = Node('B')       # Anak kiri root dengan nilai 'B'
    tree.root.right = Node('C')      # Anak kanan root dengan nilai 'C'
    tree.root.left.left = Node('D')  # Anak kiri dari 'B' dengan nilai 'D'
    tree.root.left.right = Node('E') # Anak kanan dari 'B' dengan nilai 'E'

    # Menampilkan struktur pohon secara visual
    print("Binary Tree Structure:")
    print_tree_structure()

    # Melakukan traversal dan menampilkan hasilnya
    print("\nTraversal Results:")
    
    # Traversal inorder (Kiri - Root - Kanan)
    print(f"Inorder: {' → '.join(tree.inorder_traversal(tree.root))}")
    
    # Traversal preorder (Root - Kiri - Kanan)
    print(f"Preorder: {' → '.join(tree.preorder_traversal(tree.root))}")
    
    # Traversal postorder (Kiri - Kanan - Root)
    print(f"Postorder: {' → '.join(tree.postorder_traversal(tree.root))}")


if __name__ == "__main__":
    # Eksekusi program utama
    main()

###SOAL NOMER 2###
from collections import deque

# Kelas untuk merepresentasikan graf menggunakan adjacency list
class GraphAdjacencyList:
    def __init__(self):
        self.graph = {}  # Dictionary untuk menyimpan adjacency list

    def add_edge(self, u, v):
        """Menambahkan edge antara simpul u dan v"""
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append(v)
        self.graph[v].append(u)  # Karena graf tidak berarah

    def dfs(self, start):
        """Melakukan DFS secara rekursif"""
        visited = set()  # Set untuk menyimpan simpul yang sudah dikunjungi
        result = []      # List untuk menyimpan urutan simpul yang dikunjungi

        def dfs_helper(node):
            visited.add(node)  # Tandai simpul sebagai dikunjungi
            result.append(node)  # Tambahkan simpul ke hasil
            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    dfs_helper(neighbor)  # Panggil DFS untuk neighbor yang belum dikunjungi

        dfs_helper(start)
        return result

    def bfs(self, start):
        """Melakukan BFS menggunakan antrian"""
        visited = set()  # Set untuk menyimpan simpul yang sudah dikunjungi
        queue = deque([start])  # Antrian untuk BFS
        visited.add(start)  # Tandai simpul awal sebagai dikunjungi
        result = []  # List untuk menyimpan urutan simpul yang dikunjungi

        while queue:
            node = queue.popleft()  # Ambil simpul dari antrian
            result.append(node)  # Tambahkan simpul ke hasil
            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)  # Tandai neighbor sebagai dikunjungi
                    queue.append(neighbor)  # Tambahkan neighbor ke antrian

        return result


# Kelas untuk merepresentasikan graf menggunakan adjacency matrix
class GraphAdjacencyMatrix:
    def __init__(self, size):
        self.size = size  # Ukuran matriks
        self.matrix = [[0] * size for _ in range(size)]  # Matriks nol

    def add_edge(self, u, v):
        """Menambahkan edge antara simpul u dan v"""
        self.matrix[u][v] = 1  # Tandai edge dari u ke v
        self.matrix[v][u] = 1  # Tandai edge dari v ke u (graf tidak berarah)

    def dfs(self, start):
        """Melakukan DFS secara rekursif"""
        visited = set()  # Set untuk menyimpan simpul yang sudah dikunjungi
        result = []      # List untuk menyimpan urutan simpul yang dikunjungi

        def dfs_helper(node):
            visited.add(node)  # Tandai simpul sebagai dikunjungi
            result.append(chr(node + 65))  # Tambahkan simpul ke hasil (A=65, B=66, dst)
            for neighbor in range(self.size):
                if self.matrix[node][neighbor] == 1 and neighbor not in visited:
                    dfs_helper(neighbor)  # Panggil DFS untuk neighbor yang belum dikunjungi

        dfs_helper(start)
        return result

    def bfs(self, start):
        """Melakukan BFS menggunakan antrian"""
        visited = set()  # Set untuk menyimpan simpul yang sudah dikunjungi
        queue = deque([start])  # Antrian untuk BFS
        visited.add(start)  # Tandai simpul awal sebagai dikunjungi
        result = []  # List untuk menyimpan urutan simpul yang dikunjungi

        while queue:
            node = queue.popleft()  # Ambil simpul dari antrian
            result.append(chr(node + 65))  # Tambahkan simpul ke hasil
            for neighbor in range(self.size):
                if self.matrix[node][neighbor] == 1 and neighbor not in visited:
                    visited.add(neighbor)  # Tandai neighbor sebagai dikunjungi
                    queue.append(neighbor)  # Tambahkan neighbor ke antrian

        return result


# Fungsi utama untuk menjalankan program
def main():
    # Minta input pengguna untuk memilih representasi graf
    choice = input("Pilih representasi graf (list/matrix): ").strip().lower()

    # Membuat graf berdasarkan pilihan pengguna
    if choice == 'list':
        graph = GraphAdjacencyList()
        graph.add_edge('A', 'B')
        graph.add_edge('A', 'C')
        graph.add_edge('B', 'D')
        graph.add_edge('C', 'D')
    elif choice == 'matrix':
        graph = GraphAdjacencyMatrix(4)  # 4 simpul: A, B, C, D
        graph.add_edge(0, 1)  # A-B
        graph.add_edge(0, 2)  # A-C
        graph.add_edge(1, 3)  # B-D
        graph.add_edge(2, 3)  # C-D
    else:
        print("Pilihan tidak valid!")
        return

    # Melakukan traversal DFS dan BFS dari simpul A
    if choice == 'list':
        dfs_result = graph.dfs('A')
        bfs_result = graph.bfs('A')
    else:
        dfs_result = graph.dfs(0)  # 0 untuk A
        bfs_result = graph.bfs(0)  # 0 untuk A

    # Menampilkan hasil traversal
    print(f"DFS ({choice.capitalize()}) dari A: {' '.join(dfs_result)}")
    print(f"BFS ({choice.capitalize()}) dari A: {' '.join(bfs_result)}")


# Menjalankan fungsi utama
if __name__ == "__main__":
    main()
