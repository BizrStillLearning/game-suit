import random
import time
import winsound
from colorama import Fore, Style, init

# Inisialisasi warna otomatis
init(autoreset=True)

# Skor awal
skor_pemain = 0
skor_komputer = 0
target_skor = 3

# Pilihan dan emoji
pilihan = ["Gunting ✂️", "Batu 🪨", "Kertas 📄"]

print(Fore.CYAN + "🎮=== Game Suit Gunting, Batu, Kertas ===🎮")
print(Fore.YELLOW + f"🏁 Siapa duluan mencapai {target_skor} poin akan menang!\n")

# Loop selama belum ada yang mencapai skor 3
while skor_pemain < target_skor and skor_komputer < target_skor:
    print(Fore.YELLOW + "Pilih:")
    print("1 = Gunting ✂️")
    print("2 = Batu 🪨")
    print("3 = Kertas 📄")

    # Input pemain
    try:
        pemain = int(input(Fore.WHITE + "Masukkan pilihan kamu (1/2/3): "))
        if pemain < 1 or pemain > 3:
            print(Fore.RED + "⚠️ Pilihan tidak valid! Pilih angka 1, 2, atau 3.")
            continue
    except ValueError:
        print(Fore.RED + "⚠️ Harus angka, bukan huruf!")
        continue

    # Komputer pilih acak
    komputer = random.randint(1, 3)

    # Animasi loading
    print(Fore.MAGENTA + "\nSuit", end="", flush=True)
    winsound.Beep(800, 200)
    for _ in range(3):
        print(".", end="", flush=True)
        winsound.Beep(600, 200)
        time.sleep(0.3)
    print("\n")

    # Tampilkan pilihan
    print(Fore.CYAN + f"Kamu memilih: {pilihan[pemain - 1]}")
    print(Fore.CYAN + f"Komputer memilih: {pilihan[komputer - 1]}")

    # Tentukan hasil
    if pemain == komputer:
        print(Fore.BLUE + "🤝 Hasil: Seri!")
        winsound.Beep(500, 300)
    elif (pemain == 1 and komputer == 3) or (pemain == 2 and komputer == 1) or (pemain == 3 and komputer == 2):
        print(Fore.GREEN + "🏆 Hasil: Kamu Menang Ronde Ini!")
        skor_pemain += 1
        winsound.Beep(1000, 400)
    else:
        print(Fore.RED + "💀 Hasil: Kamu Kalah Ronde Ini!")
        skor_komputer += 1
        winsound.Beep(300, 400)

    # Skor sementara
    print(Fore.WHITE + f"\n📊 Skor sementara:")
    print(f"   Kamu     : {Fore.GREEN}{skor_pemain}")
    print(f"   Komputer : {Fore.RED}{skor_komputer}")
    print(Fore.YELLOW + "=============================\n")
    time.sleep(1)

# Setelah salah satu skor mencapai 3
print(Fore.CYAN + "\n🏁=== HASIL AKHIR ===🏁")
print(f"Skor Akhir: Kamu {skor_pemain} - {skor_komputer} Komputer")

if skor_pemain == target_skor:
    print(Fore.GREEN + "🎉 SELAMAT! Kamu menang permainan ini!")
    winsound.Beep(1200, 400)
    winsound.Beep(1500, 500)
elif skor_komputer == target_skor:
    print(Fore.RED + "😢 Sayang sekali, komputer menang kali ini.")
    winsound.Beep(400, 500)
    winsound.Beep(300, 400)

print(Fore.CYAN + "\nTerima kasih sudah bermain! 👋")
