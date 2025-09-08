class Node:
    def _init_ (self,data):
        self.data= data
        self.left= None
        self.right= None
    
if __name__ =="__main__":
    #buat node-nodenya
    nodeA = Node("A")
    nodeB = Node("B")
    nodeC = Node("C")
    nodeD = Node("D")
    nodeE = Node("E")
    nodeF = Node("F")
    
    #buat relasi hierarchicalnya
    nodeA.left= nodeB;
    nodeA.right= nodeC;
    nodeB.left= nodeD;
    nodeB.right= nodeE;
    nodeC.left= nodeF;

    #display the data
    print("root mode is:",nodeA.data)
    print("left child of root is:",nodeA.left.data)
    print("right child of root is:",nodeA.right.data)

    print("-------")
    print("left child of left cild of root is (anaknya dari ")



    
