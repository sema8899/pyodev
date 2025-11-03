
# Kullanıcıdan kenar uzunluklarını al
kisa = float(input("Kısa kenarı girin: "))
uzun = float(input("Uzun kenarı girin: "))

# Alan ve çevreyi hesapla
alan = kisa * uzun
cevre = 2 * (kisa + uzun)

# Sonuçları ekrana yazdır
print("Dikdörtgenin alanı:", alan)
print("Dikdörtgenin çevresi:",cevre)
