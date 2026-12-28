    nama    : muhammad salman alfarisi
    nim     : 250403010036 
    Kelas   : B

SCREENSHOOT

![hasil unittest](unitestrun.png)
![hasil progam](test%20praktikum10.png)


SOAL

    1. Mengapa operasi inorder_traversal() pada struktur Binary Search Tree selalu 
    menghasilkan urutan elemen dari kecil ke besar (ascending), terlepas dari bagaimana 
    urutan data tersebut pertama kali disisipkan? 

    2. Pada Kasus 3 (penghapusan simpul dengan 2 anak), selain menggunakan In-Order 
    Successor (nilai terkecil di subtree kanan), kita juga dapat menggunakan In-Order 
    Predecessor. Di manakah letak In-Order Predecessor tersebut dan mengapa 
    penggantian dengan salah satu dari keduanya tetap menjaga properti validitas BST? 

    3. Jelaskan mengapa pustaka standar modern seperti std::map di C++ dan TreeMap di 
    Java lebih memilih menggunakan Red-Black Tree dibandingkan AVL Tree untuk struktur 
    penyimpanan key-value umum, meskipun pencarian pada AVL Tree sedikit lebih cepat! 

JAWAB

    1. inorder_traversal() mengunjungi subtree kiri, root, lalu subtree kanan. Karena nilai kiri lebih kecil dan nilai kanan lebih besar, hasilnya selalu ascending.
    2. In-Order Predecessor adalah nilai terbesar di subtree kiri. Successor maupun predecessor dapat digunakan karena keduanya menjaga aturan nilai kiri lebih kecil dan nilai kanan lebih besar.
    3. Red-Black Tree membutuhkan lebih sedikit rotasi saat insert dan delete. Walaupun AVL lebih cepat saat pencarian, Red-Black Tree lebih efisien untuk penggunaan umum yang sering mengubah data.