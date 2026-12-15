"""
2-amaliy mashg'ulot — Python dasturlash asoslari
Talaba: Samandar Qobilmurodov

README.md talablariga muvofiq:
1. O'zgaruvchilar
2. Arifmetik amallar
3. Shart operatorlari
4. For sikli
5. List va Dictionary
6. O'rtacha bahoni hisoblash

Ishga tushirish: python 2-amaliyot_python_Samandar_Qobilmurodov.py
"""

# 1. O'ZGARUVCHILAR
talaba_ismi = "Samandar Qobilmurodov"
guruh = "S210-22"
fan = "Python dasturlash"
baho_1 = 86
baho_2 = 92

print("=" * 60)
print("2-AMALIY MASHG'ULOT — PYTHON")
print("=" * 60)
print(f"Talaba: {talaba_ismi}")
print(f"Guruh: {guruh}")
print(f"Fan: {fan}")

# 2. ARIFMETIK AMALLAR
a = 24
b = 5

print("\n1. ARIFMETIK AMALLAR")
print(f"a = {a}, b = {b}")
print(f"Yig'indi: {a} + {b} = {a + b}")
print(f"Ayirma: {a} - {b} = {a - b}")
print(f"Ko'paytma: {a} * {b} = {a * b}")
print(f"Butun bo'lish: {a} // {b} = {a // b}")
print(f"Qoldiq: {a} % {b} = {a % b}")
print(f"Daraja: {a} ** 2 = {a ** 2}")

# 3. SHART OPERATORLARI
print("\n2. SHART OPERATORLARI")

if baho_1 >= 90:
    natija = "A'lo"
elif baho_1 >= 80:
    natija = "Yaxshi"
elif baho_1 >= 70:
    natija = "Qoniqarli"
else:
    natija = "Qoniqarsiz"

print(f"{talaba_ismi} olgan baho: {baho_1}")
print(f"Natija: {natija}")

# 4. FOR SIKLI
print("\n3. FOR SIKLI")
print("1 dan 5 gacha bo'lgan sonlar:")
for son in range(1, 6):
    print(son, end=" ")
print()

baholar = [86, 92, 78, 95, 88]
print("Baholar ro'yxati:")
for indeks, baho in enumerate(baholar, start=1):
    print(f"{indeks}-bah o: {baho}")

# 5. LIST VA DICTIONARY
print("\n4. LIST VA DICTIONARY")

fanlar = ["Matematika", "Python", "Ma'lumotlar tahlili"]
print("Fanlar (list):")
for fan_nomi in fanlar:
    print("-", fan_nomi)

talaba = {
    "ism": "Samandar Qobilmurodov",
    "guruh": "S210-22",
    "fan": "Python",
    "baho": 86
}
print("\nTalaba ma'lumotlari (dictionary):")
for kalit, qiymat in talaba.items():
    print(f"{kalit}: {qiymat}")

# 6. O'RTACHA BAHONI HISOBLASH
print("\n5. O'RTACHA BAHONI HISOBLASH")

talabalar_baholari = {
    "Ali": [85, 90, 88],
    "Vali": [78, 82, 80],
    "Malika": [95, 93, 97],
    "Samandar Qobilmurodov": [86, 92, 88]
}

umumiy_baholar = []
for ism, baholar_royxati in talabalar_baholari.items():
    ortacha = sum(baholar_royxati) / len(baholar_royxati)
    umumiy_baholar.extend(baholar_royxati)
    print(f"{ism}: {baholar_royxati} | O'rtacha: {ortacha:.2f}")

guruh_ortachasi = sum(umumiy_baholar) / len(umumiy_baholar)
print(f"\nBarcha baholarning umumiy o'rtachasi: {guruh_ortachasi:.2f}")

# Yakuniy xulosa
print("\n6. XULOSA")
print("Ushbu amaliy mashg'ulotda Python tilining asosiy konstruktsiyalari")
print("o'rganildi va amaliy misollar orqali qo'llanildi.")
print("O'zgaruvchilar, arifmetik amallar, shartlar, sikllar,")
print("list, dictionary hamda o'rtacha qiymatni hisoblash bajarildi.")
