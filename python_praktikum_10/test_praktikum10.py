import unittest

from praktikum_10 import BSTNode, BinarySearchTree, left_rotate, right_rotate


class TestBSTAndAVL(unittest.TestCase):
    def setUp(self):
        self.bst = BinarySearchTree()

        for val in [50, 30, 70, 20, 40, 60, 80]:
            self.bst.insert(val)

    def test_insert_and_inorder(self):
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80]
        )

    def test_search(self):
        self.assertTrue(self.bst.search(40))
        self.assertTrue(self.bst.search(80))
        self.assertFalse(self.bst.search(99))

    def test_delete_all_cases(self):
        # Kasus: Hapus leaf node
        self.bst.delete(20)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [30, 40, 50, 60, 70, 80]
        )

        # Kasus: Hapus node dengan satu anak
        self.bst.delete(30)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 50, 60, 70, 80]
        )

        # Kasus: Hapus node dengan dua anak
        self.bst.delete(50)
        self.assertEqual(self.bst.root.key, 60)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 60, 70, 80]
        )

    def test_skewed_vs_balanced_height(self):
        skewed = BinarySearchTree()

        for val in [10, 20, 30, 40]:
            skewed.insert(val)

        self.assertEqual(skewed.get_height(skewed.root), 3)
        self.assertEqual(skewed.get_balance_factor(skewed.root), -3)

    def test_avl_rotations(self):
        # Uji kasus Left-Left
        root_ll = BSTNode(30)
        root_ll.left = BSTNode(20)
        root_ll.left.left = BSTNode(10)

        new_root = right_rotate(root_ll)

        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertEqual(new_root.right.key, 30)

        # Uji kasus Right-Right
        root_rr = BSTNode(10)
        root_rr.right = BSTNode(20)
        root_rr.right.right = BSTNode(30)

        new_root_rr = left_rotate(root_rr)

        self.assertEqual(new_root_rr.key, 20)
        self.assertEqual(new_root_rr.left.key, 10)
        self.assertEqual(new_root_rr.right.key, 30)


if __name__ == '__main__':
      # Tugas 1: Insert, inorder, dan search
    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for value in data:
        bst.insert(value)

    print('Inorder traversal:', bst.inorder_traversal())
    print('Search 40:', bst.search(40))
    print('Search 99:', bst.search(99))

    # Tugas 2: Penghapusan tiga kasus
    bst_delete = BinarySearchTree()

    for value in data:
        bst_delete.insert(value)

    bst_delete.delete(20)
    print('Setelah menghapus 20:', bst_delete.inorder_traversal())

    bst_delete.delete(30)
    print('Setelah menghapus 30:', bst_delete.inorder_traversal())

    bst_delete.delete(50)
    print('Setelah menghapus 50:', bst_delete.inorder_traversal())
    print('Root baru:', bst_delete.root.key)

    # Tugas 3: Perbandingan balanced tree dan skewed tree
    bst_balanced = BinarySearchTree()

    for value in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(value)

    print('\nBalanced Tree')
    print('Tinggi:', bst_balanced.get_height(bst_balanced.root))
    print('Balance Factor:', bst_balanced.get_balance_factor(bst_balanced.root))

    bst_skewed = BinarySearchTree()

    for value in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(value)

    print('\nSkewed Tree')
    print('Tinggi sebelum rotasi:', bst_skewed.get_height(bst_skewed.root))
    print(
        'Balance Factor sebelum rotasi:',
        bst_skewed.get_balance_factor(bst_skewed.root)
    )

    bst_skewed.root = left_rotate(bst_skewed.root)

    print('Tinggi setelah rotasi kiri:', bst_skewed.get_height(bst_skewed.root))
    print(
        'Balance Factor setelah rotasi kiri:',
        bst_skewed.get_balance_factor(bst_skewed.root)
    )

    # Demonstrasi Right Rotation
    root_ll = BSTNode(30)
    root_ll.left = BSTNode(20)
    root_ll.left.left = BSTNode(10)

    new_root_ll = right_rotate(root_ll)
    print('\nRoot setelah Right Rotation:', new_root_ll.key)

    # Demonstrasi Left Rotation
    root_rr = BSTNode(10)
    root_rr.right = BSTNode(20)
    root_rr.right.right = BSTNode(30)

    new_root_rr = left_rotate(root_rr)
    print('Root setelah Left Rotation:', new_root_rr.key)
    unittest.main()