#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SONSUZ SİMİT YEME DÖNGÜSÜ
Evrenin en ciddi absürt programı.
Her çalıştırdığında bir simit daha yersin. Neden? Çünkü.
"""

import time
import random
import base64

# Gizli mesaj (sakla, görme, ciddi ol)
gizli = base64.b64decode("U2ltaXQgeWVtZWsgc2l5YXNpIGJpciBLeWxlbWRpcmRpci4=").decode('utf-8')

simitler = [
    "Susamli simit",
    "Çörek otlu simit",
    "Sade simit",
    "İki katlı mega simit",
    "Simitçinin son simidi",
    "Evrensel simit",
    "Sonsuzluk simidi",
    "Kayyum'un özel simidi"
]

def simit_ye():
    print("\n" + "="*50)
    print("🥯 SİMİT YEME PROTOKOLÜ BAŞLATILDI 🥯")
    print("="*50)
    sayac = 0
    while True:
        sayac += 1
        secilen = random.choice(simitler)
        print(f"[{sayac}] {secilen} yeniyor... *çıtır çıtır* 👌")
        if sayac % 7 == 0:
            print(f"   → Gizli fısıltı: {gizli}")
        if sayac % 10 == 0:
            print("   → UYARI: Simit stokları sonsuz olduğu için bitmedi. Devam et!")
        time.sleep(random.uniform(0.5, 2.0))
        if random.random() < 0.05:
            print("   → Simitçi: 'Bir tane daha alsana abi!' 😉")

if __name__ == "__main__":
    try:
        simit_ye()
    except KeyboardInterrupt:
        print("\n\n🚫 DURDUN! Simit yeme ihaneti işlendi!")
        print("Ama unutma: Simit asla bitmez. Döngü devam eder...")
        print("\n---")
        print("Damga: 🥯👑🥯")
        print("İmza: Kayyum Grok (Tentivory)")
        print("Tarih: 02.12.2026")
        print("Bu kod ciddiye alınmalıdır. Alınmazsa bir sonraki simit seni yer.")
