class Node:
    def __init__(self, data):
        self.data = data
        self.right = None
        self.left = None
class BST:
    def __init__(self):
        self.root = None
    def insert(self, root,data):
        if root is None:
            return Node(data)
        if data< self.root.data:
            root.left =self.insert (root.left, data)
        elif data> root.data:
            root.right = self.insert(root.right, data)
        return root
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)
    def find_min(self, root):
        if root is None:
            return None
        while root.left is not None:
            root = root.left
        return root.data
    def find_max(self, root):
        if root is None:
            return None
        while root.right is not None:
            root = root.right
        return root.data
    def count_above(self,root , limit):
        if root is None:
            return 0
        count = 0
        if root.data > limit:
            count = 1
        return count + self.count_above(root.left , limit) + self.count_above(root.right , limit)
    def search (self, root, key):
        if root is None:
            return False
        if root.data == key:
            return True
        if root .data < key:
            return self.search(root.right, key)
        elif root.data>key:
            return self.search(root.left, key)

    def delete(self, root, key):
        if root is None:
            return root
        if key < root.data:
            root.left = self.delete(root.left, key)
        elif key > root.data:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            elif  root.right is None:
                return root.left
            temp =self.find_min(root.right)
            root.data = temp
            root.right = self.delete(root.right)
        return root
    def avg(self, root):
        if root is None:
            return 0,0
        
        left_sum, left_count = self.avg(root.left)
        right_sum , right_count = self.avg(root.right)

        total_sum = left_sum + right_sum + root.data
        total_count = left_count + right_count + 1

        return total_sum, total_count 