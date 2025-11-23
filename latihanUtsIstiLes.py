#                                   ULANGAN TENGAH SEMESTER
#nama   : ISTIQOMAH
#NPM    : 250305012
#Kelas  : 1 B Pendidikan Informatika

# 1. Minta input dari pengguna
try:
    angka = int(input("Masukkan sebuah bilangan (maksimal 7 digit): "))

    #2. Proses perhitungan nilai tempat
    if 0 <= angka <= 1945789:

        jutaan = angka // 1000000
        sisa_jutaan = angka % 1000000

        ratus_ribuan = sisa_jutaan // 100000
        sisa_ratus_ribuan = sisa_jutaan % 100000

        puluh_ribuan = sisa_ratus_ribuan // 10000
        sisa_puluh_ribuan = sisa_ratus_ribuan % 10000

        ribuan = sisa_puluh_ribuan // 1000
        sisa_ribuan = sisa_puluh_ribuan % 1000

        ratusan = sisa_ribuan // 100
        sisa_ratusan = sisa_ribuan % 100

        puluhan = sisa_ratusan // 10
        satuan  = sisa_ratusan % 10

        
        #3. Tampilan hasil sesuai format
        print(f"\nAnda memasukkan bilangan {angka} dimana: ")
        print(f"{jutaan} merupakan jutaan")
        print(f"{ratus_ribuan} merupakan ratus ribuan")
        print(f"{puluh_ribuan} merupakan puluh ribuan")
        print(f"{ribuan} merupakan ribuan")
        print(f"{ratusan} merupakan ratusan")
        print(f"{puluhan} merupakan puluhan")
        print(f"{satuan} merupakan satuan")

    else:
        print("Harap masukkan bilangan antara 0 dan 1999999.")
except ValueError:
    print("Input tidak valid! Harap masukkan angka saja.")
