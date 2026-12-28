class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    def search(self, key):
        """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)
    
    def find_min_node(self, node):
        """Mencari simpul dengan nilai kunci terkecil pada suatu subtree."""
        current = node

        while current is not None and current.left is not None:
            current = current.left

        return current


    def delete(self, key):
        """Antarmuka publik untuk menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)


    def _delete_recursive(self, node, key):
        if node is None:
            return None

        # Telusuri posisi simpul yang akan dihapus
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Simpul ditemukan. Tangani tiga kasus penghapusan.
            # Kasus tanpa anak atau hanya memiliki anak kanan
            if node.left is None:
                return node.right

            # Kasus hanya memiliki anak kiri
            elif node.right is None:
                return node.left

            # Kasus memiliki dua anak:
            # cari In-Order Successor di subtree kanan
            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)

        return node

    def get_height(self, node):
        """Menghitung tinggi pohon (jumlah edge terpanjang). Kosong = -1."""
        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )


    def get_balance_factor(self, node):
        """Menghitung Balance Factor AVL = Height(Left) - Height(Right)."""
        if node is None:
            return 0

        return self.get_height(node.left) - self.get_height(node.right)


# Fungsi rotasi AVL Tree
def right_rotate(z):
    """Melakukan Single Right Rotation untuk mengatasi kasus Left-Left (LL)."""
    y = z.left
    t3 = y.right

    # Lakukan rotasi pointer
    y.right = z
    z.left = t3

    return y


def left_rotate(z):
    """Melakukan Single Left Rotation untuk mengatasi kasus Right-Right (RR)."""
    y = z.right
    t2 = y.left

    # Lakukan rotasi pointer
    y.left = z
    z.right = t2

    return y
