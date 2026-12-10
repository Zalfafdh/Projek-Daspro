Skrining Tingkat Awal Stress dan Resiko burnout(SDGS 3)~

Program Skrining Tingkat Awal Stres dan Risiko Burnout merupakan aplikasi sederhana berbasis Python yang dibuat untuk membantu pengguna mengenali tingkat stres dan indikasi risiko burnout melalui beberapa pertanyaan reflektif.
Proyek ini berkaitan dengan Sustainable Development Goals (SDGs) nomor 3: Kehidupan Sehat dan Sejahtera (Good Health and Well-Being), khususnya dalam meningkatkan kesadaran terhadap pentingnya kesehatan mental.

•Program ini menyediakan dua pilihan skrining:

1. Stress Screening – untuk membantu pengguna mengenali pengalaman atau gejala stres.
2. Burnout Screening – untuk membantu pengguna mengenali tanda-tanda kelelahan berkepanjangan atau risiko burnout.


•Tujuan program ini dibuat untuk: -Meningkatkan kesadaran mengenai pentingnya kesehatan mental.
-Membantu pengguna mengenali pengalaman stres dan tanda-tanda burnout.
-Memberikan gambaran awal berdasarkan jawaban pengguna.
-Memberikan saran sederhana sesuai hasil skrining.

•Cara Menjalankan Program:
1. Buka terminal, kemudian jalankan perintah berikut:
git clone [https://github.com/Zalfafdh/Projek-Daspro.git]

Setelah proses selesai, masuk ke folder proyek:
cd [NAMA-FOLDER-PROYEK]

2. Buka folder proyek menggunakan Visual Studio Code.
Pastikan seluruh file program berada dalam folder yang sama dan periksa nama file Python utama yang akan dijalankan.

3. Buka terminal pada Visual Studio Code, kemudian jalankan:
python [nama_file.py]

nama_file.py bisa diganti dengan nama file Python utama dalam repository.

4. Setelah program berjalan, pengguna akan melihat menu utama dengan pilihan:

1. Stress Screening
2. Burnout Screening
3. Keluar

Pilih salah satu jenis skrining, jawab seluruh pertanyaan sesuai kondisi yang dirasakan, kemudian program akan menampilkan hasil berdasarkan total skor.
Riwayat hasil skrining juga dapat disimpan ke dalam file teks apabila fitur penyimpanan telah diaktifkan pada program.

•Pembagian kontribusi

bagian 1 (Sarah Aurel) 
Menambakan tampilan awal program dan pilihan yang tersedia bagi pengguna.

Konsep Python yang digunakan:

-while True untuk mengulang menu.
-input() untuk menerima pilihan pengguna.

Bagian 2 (Anugerah Nduru) 
Menambahkan proses skrining stres, mulai dari menampilkan pertanyaan hingga menerima jawaban pengguna.

Konsep Python yang digunakan:

-if, elif, dan else untuk menentukan menu yang dipilih.
-input() untuk menerima jawaban.
-int() untuk mengubah jawaban menjadi bilangan bulat.
-list dan .append() untuk menampung skor jawaban.

Bagian 3 (Bayu Sugara) 
Meambahkan program mengolah total skor dan menentukan kategori hasil skrining.

Konsep Python yang digunakan:

-sum() untuk menjumlahkan skor.
-Percabangan if, elif, dan else untuk menentukan kategori.
-print() untuk menampilkan hasil dan saran.

bagian 4 (Alya Jihan) 
Menambahkan proses skrining burnout yang sama seperti stress skrining tetapi memiliki pertanyaan dan perhitungan skor tersendiri.

Konsep Python yang digunakan:

-Percabangan if dan elif.
-List untuk menyimpan skor jawaban.
-sum() untuk menghitung total skor.

bagian 5 (Zalfa Fadhillah)
Menambahkan program menyimpan riwayat hasil skrining ke file teks dan memberikan pilihan kepada pengguna untuk melakukan skrining kembali atau keluar.

Konsep Python yang digunakan:

-open() untuk membuka file.
-Mode "a" untuk menambahkan data tanpa menghapus riwayat sebelumnya.
-write() untuk menulis riwayat.
-close() untuk menutup file.
-while True dan break untuk mengatur pengulangan program.
