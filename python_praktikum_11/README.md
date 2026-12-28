    nama    : muhammad salman alfarisi
    nim     : 250403010036 
    Kelas   : B

screenshot

![Hasil program](Test_praktikum11%20run.png)

![Hasil unittest](Unittestrun.png)


SOAL
    
    1.Perhatikan matriks hasil cetakan Anda untuk graf tak berarah (undirected). Pola simetri 
    apa yang terlihat terhadap diagonal utama matriks? Mengapa pola tersebut berubah jika 
    parameter directed=True diaktifkan? 
    
    2.Jelaskan mengapa pada implementasi bfs(), perintah visited.add(neighbor) 
    wajib dieksekusi tepat saat neighbor dimasukkan ke dalam queue (enqueue), dan 
    bukan saat dikeluarkan (dequeue)! 

    3.Mengapa algoritma BFS selalu menjamin ditemukannya jalur terpendek berdasarkan 
    jumlah sisi (unweighted shortest path), sedangkan DFS tidak menjamin hal tersebut? 

JAWAB

    1. Matriks graf tak berarah simetris terhadap diagonal utama karena sisi berlaku dua arah. Jika directed=True, sisi hanya berlaku satu arah, jadi matriks tidak harus simetris.    
    
    2. Simpul ditandai saat masuk antrean agar tidak dimasukkan berkali-kali oleh tetangga yang berbeda.
    
    3. BFS menjelajahi simpul berdasarkan jarak dari titik awal, sehingga menemukan jalur dengan jumlah sisi paling sedikit. DFS menelusuri satu jalur sampai dalam, jadi belum tentu jalurnya yang terpendek.
