print("==============================================")
print("Skrining awal Tingkat stres dan resiko Burnout")
print("==============================================")

nama = input("Isi Nama Kamu : ")
umur = input("Isi Umur kamu : ")
tanggal = input("Tanggal kamu menjalankan program(dd/mm/yy): ")

file = open("History.txt", "a") 

while True:
  print("\n==========")
  print("   MENU")
  print("==========\n")
  print("1. Stress Screening")
  print("2. Burnout Screening")
  print("3. Keluar")
  pilihan = int(input("\nMasukkan pilihan Anda : "))

  if pilihan == 1:
    skala = []
    print("Anda memilih Stress Screning!\n")
    print("Pertanyaan 1")
    skala.append(int(input("Seberapa besar skala saat kamu merasa kewalahan saat menghadapi berbagai kegiatan dalam kehidupan sehari hari?(0-3): ")))
    print("\nPertanyaan 2")
    skala.append(int(input("Seberapa berat kamu merasa sulit untuk mengendalikan situasi yang terjadi?(0-3): ")))
    print("\nPertanyaan 3")
    skala.append(int(input("Seberapa sulit kamu untuk bersantai karena memikirkan berbagai masalah?(0-3): ")))
    print("\nPertanyaan 4")
    skala.append(int(input("Seberapa besar skala saat kamu tegang/khawatir ketika menghadapi situasi?(0-3): ")))
    print("\nPertanyaan 5")
    skala.append(int(input("Seberapa berat saat kamu kesulitan untuk menyelesaikan hal-hal yang harus kamu lakukan?(0-3): ")))
    print("\nPertanyaan 6")
    skala.append(int(input("Seberapa sering kamu merasa kesulitan menikmati waktu istirahat karena memikirkan tanggung jawab?(0-3): ")))
    print("\nPertanyaan 7")
    skala.append(int(input("Seberapa sulit bagimu untuk tetap tenang ketika menghadapi situasi yang tidak sesuai harapan?(0-3): ")))
    print("\nPertanyaan 8")
    skala.append(int(input("Seberapa sering kamu merasa pikiranmu dipenuhi oleh berbagai masalah?(0-3): ")))
    print("\nPertanyaaan 9")
    skala.append(int(input("Seberapa besar tekanan yang kamu rasakan ketika menghadapi perubahan yang tidak terduga?(0-3):")))
    print("\nPertanyaan 10")
    skala.append(int(input("Seberapa sering kamu merasa kehilangan motivasi untuk melakukan aktivitas sehari-hari?(0-3):")))

    total = sum(skala)

    print("\n==HASIL TES STRESS SCREENING==")
    file.write("==HASIL TES STRESS SCREENING==\n")
    print(f"\nskor Kamu: {total} dari 20")
    file.write(f"\nNama : {nama}\nUmur : {umur}\nTanggal : {tanggal}\n") 
    file.write(f"\nSkor : {total}")

    if total >= 16:
      print("Tekanan sering dirasakan")
      print("Saran : cobalah beristirahat dan berbicara dengan orang yang kamu percaya")

    elif total >= 11:
      print("Tekanan cukup sering dirasakan")
      print("Saran : Kenali sumber tekanan dan coba atur aktivitas")

    elif total >= 6:
      print("Beberapa tekanan muncul")
      print("Saran : Pertahankan keseimbangan Aktivitas")

    else:
      print("Tekanan sedikit")
      print("Saran : Pertahankan kebiasaan yang positif")

    print("\nCatatan : Hasil ini bukan diagnosis Medis, melainkan sebagai refleksi sementara")

    ulang = int(input("\nApakah kamu ingin mengulangi tes? (1/0): "))
    if ulang == 1:
      continue
    else:
      print("\nTerimakasih karena telah menggunakan program!")

      break


  elif pilihan == 2:
    skala = []
    print("Anda memilih Burnout Screening")
    print("\nPertanyaan 1")
    skala.append(int(input("Seberapa sering kamu merasa kelelahan setelah melakukan rutinitas?(0-3): ")))
    print("\nPertanyaan 2")
    skala.append(int(input("Seberapa sering kamu merasa sulit untuk memulai aktivitas yang biasa kamu lakukan?(0-3): ")))
    print("\nPertanyaan 3")
    skala.append(int(input("Seberapa sering kamu kehilangan motivasi terhadap hal yang dulu penting?(0-3): ")))
    print("\nPertanyaan 4")
    skala.append(int(input("Seberapa sering kamu merasa butuh waktu lama untuk pulih setelah melakukan berbagai aktivitas?(0-3): ")))
    print("\nPertanyaan 5")
    skala.append(int(input("Seberapa sering kamu merasa kemampuanmu menurun dalam menyelesaikan aktivitas sehari-hari?(0-3): ")))
    print("\nPertanyaan 6")
    skala.append(int(input("Seberapa sulit kamu berkonsentrasi saat mengerjakan tugas atau aktifitas?(0-3):")))
    print("\nPertanyaan 7")
    skala.append(int(input("Seberapa sering kamu merasa terbebani oleh banyaknya tugas atau tanggung jawab?)0-3):")))
    print("\nPertanyaan 8")
    skala.append(int(input("Seberapa sering kamu mudah merasa tersinggung atau emosional ketika menghadapi tekanan?(0-3): ")))
    print("\nPertanyaan 9")
    skala.append(int(input("Seberapa sering kamu merasa aktivitas sehari hari menguras energi mentalmu?(0-3):")))
    print("\nPertanyaan 10")
    skala.append(int(input("Seberapa sering kamu merasa puas dengan hasil pekerjaan atau aktivitas yang telah kamu lakukan?(0-3):")))

    total = sum(skala)
    print("\n==HASIL TES BURNOUT SCREENING==")
    print(f"\nskor Kamu: {total} dari 20")
    if total >= 16:
      print("Kelelahan sering dirasakan")
      print("Saran : Prioritaskan waktu istirahat, kurang aktivitas yang bisa ditunda")

    elif total >= 11:
      print("Tanda Kelelahan cukup sering dirasakan")
      print("Saran : Atur kembali aktivitas, Bagi tugas menjadi bagian yang lebih kecil")

    elif total >= 6:
      print("Kelelahan mulai dirasakan")
      print("Saran : Perhatikan dan kurangi aktivitas yang menguras energi")

    else:
      print("Kelelahan sedikit")
      print("Saran : Pertahankan kebiasaan istirahat yang baik")

    print("\nCatatan : Hasil ini bukan diagnosis Medis, melainkan sebagai refleksi sementara")

    ulang = int(input("\nApakah kamu ingin mengulangi tes? (1/0): "))
    
    if ulang == 1:
      continue
    else:
      print("\nTerimakasih karena telah menggunakan program!")
      break

  elif pilihan == 3:
    print("Terimakasih karena telah menggunakan Program!")
    break

  else:
    print("Pilihan tidak Valid! Silahkan Ulang")
