import random

def komputer_memilih_angka():
    angka_minimal = 1
    angka_maximal = 100
    return random.randint(angka_minimal, angka_maximal)




def permainan_dimulai():
    random_number = komputer_memilih_angka()
    kesempatan = 0
    while True:
        try:
            masukkan_tebakan = input("Masukkan Tebakan Anda: ")
            validasi_tebakan = int(masukkan_tebakan)
        except ValueError:
            print("ERROR:TEBAKAN HARUS BERUPA ANGKA!!")
            continue
        kesempatan +=1
        if validasi_tebakan < random_number:
            print("TEBAKAN ANGKA ANDA TERLALU KECIL!!")
        elif validasi_tebakan > random_number:
            print("TEBAKAN ANGKA ANDA TERLALU BESAR!!")
        else:
            print("SELAMAT!! TEBAKAN ANDA BENAR!")
            print(f"KESEMPATAN MENEBAK ANDA: {kesempatan}")
            break

permainan_dimulai()