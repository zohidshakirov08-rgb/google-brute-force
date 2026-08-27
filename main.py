import os
import time
import sys

def ekranni_tozala():
    os.system('clear')

def google_brute_force():
    ekranni_tozala()
    print("=" * 55)
    print("   🌐 GOOGLE MAINFRAME PENETRATION SYSTEM v4.0 🌐   ")
    print("=" * 55)
    print("[+] Nishon Server : admin@google.com")
    print("[+] Xavfsizlik    : FIREWALL BYPASSING...")
    print("[⚙️] Google kiber-lug'ati yuklanmoqda...")
    print("=" * 55)
    time.sleep(1.5)

    # 1. Google tizimlarini buzish uchun maxsus tayyorlangan hakerlik lug'ati
    parollar_lugati = [
        "123456", "password", "google2026", "admin123", "mainframe",
        "stark_industries", "pleygames0827", "zohid_hacker", "google_master_key"
    ]

    # 2. Google boshqaruv pultining haqiqiy yashirin paroli!
    yashirin_parol = "google_master_key"

    print("[🚨] GOOGLE CLOUD PORTALIDAGI BRUTE FORCE BOSHLANDI... ⚡")
    print("-" * 55)
    time.sleep(1)

    uranishlar_soni = 0
    topildi = False

    # 3. Daxshatli tezlikda parollarni Google tizimiga qarshi terish
    for taxminiy_parol in parollar_lugati:
        uranishlar_soni += 1
        
        # Terminalda parollar oqimi
        sys.stdout.write(f"  [🔓 CONNECTING]: Attempt #{uranishlar_soni:<2} | Testing Key: {taxminiy_parol:<20} -> [ BYPASSING... ]\n")
        sys.stdout.flush()
        time.sleep(0.4) # Kiber miltillash tezligi

        # Agar hakerlik kodi Google maxfiy kalitini topib olsa
        if taxminiy_parol == yashirin_parol:
            print("-" * 55)
            print(f" 🟢 [SUCCESS]: GOOGLE MAINFRAME COMPLETELY BYPASSED IN {uranishlar_soni} ATTEMPTS !!!")
            print(f" 🔑 GOOGLE SECRET KEY FOUND : [ {taxminiy_parol} ]")
            print("-" * 55)
            topildi = True
            break

    if not topildi:
        print("\n🚨 [FAILED]: Google himoya devorini yorib o'tish imkoni bo'lmadi!")

    print(" STATUS: ATTACK_SUCCESSFUL. DATA_STREAM_OPEN.")
    print("=" * 55)

# Qurolni ishga tushiramiz
google_brute_force()
