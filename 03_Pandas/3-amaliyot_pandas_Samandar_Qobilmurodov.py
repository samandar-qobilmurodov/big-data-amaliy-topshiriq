"""
3-amaliy mashg'ulot — Pandas
Talaba: Samandar Qobilmurodov

README.md dagi 7 ta talab:
1. DataFrame yaratish
2. CSV fayllar bilan ishlash
3. Ma'lumotlarni filtrlash
4. O'rtacha qiymatni hisoblash
5. GroupBy orqali guruhlash
6. Bo'sh qiymatlarni aniqlash
7. Takroriy yozuvlarni tozalash

Ishga tushirish:
    pip install pandas
    python 3-amaliyot_pandas_Samandar_Qobilmurodov.py

Dastur natijalarni konsolga chiqaradi va natijaviy CSV faylni
shu skript joylashgan papkaga saqlaydi.
"""

from pathlib import Path
import pandas as pd


def main():
    print("=" * 70)
    print("3-AMALIY MASHG'ULOT — PANDAS")
    print("Talaba: Samandar Qobilmurodov")
    print("=" * 70)

    # 1. DATAFRAME YARATISH
    print("\n1. DATAFRAME YARATISH")

    data = {
        "Ism": [
            "Ali", "Vali", "Malika", "Dilshod", "Samandar",
            "Ali", "Madina", "Jasur"
        ],
        "Guruh": [
            "S210-22", "S210-22", "S210-22", "S211-22",
            "S211-22", "S210-22", "S211-22", "S210-22"
        ],
        "Fan": [
            "Python", "Pandas", "Python", "Pandas",
            "Python", "Python", "Pandas", "Python"
        ],
        "Baho": [85, 78, 95, 88, 92, 85, None, 74],
        "Davomat": [90, 85, 98, 92, 96, 90, 89, None]
    }

    df = pd.DataFrame(data)
    print("Boshlang'ich DataFrame:")
    print(df.to_string(index=False))

    # 2. CSV FAYLLAR BILAN ISHLASH
    print("\n2. CSV FAYLLAR BILAN ISHLASH")

    output_dir = Path(__file__).resolve().parent
    input_csv = output_dir / "pandas_talabalar_malumoti.csv"
    output_csv = output_dir / "pandas_tozalangan_malumot.csv"

    # DataFrame ma'lumotlarini CSV faylga yozish
    df.to_csv(input_csv, index=False, encoding="utf-8-sig")
    print(f"Ma'lumotlar CSV faylga yozildi: {input_csv.name}")

    # CSV faylni qayta o'qish
    df = pd.read_csv(input_csv)
    print("CSV fayldan qayta o'qilgan ma'lumot:")
    print(df.to_string(index=False))

    # 3. MA'LUMOTLARNI FILTRLASH
    print("\n3. MA'LUMOTLARNI FILTRLASH")

    yuqori_baholar = df[df["Baho"] >= 85]
    print("Bahosi 85 yoki undan yuqori bo'lgan talabalar:")
    print(yuqori_baholar.to_string(index=False))

    python_talabalari = df[df["Fan"] == "Python"]
    print("\nPython fanini o'rganayotgan talabalar:")
    print(python_talabalari.to_string(index=False))

    # 4. O'RTACHA QIYMATNI HISOBLASH
    print("\n4. O'RTACHA QIYMATNI HISOBLASH")

    ortacha_baho = df["Baho"].mean()
    ortacha_davomat = df["Davomat"].mean()

    print(f"Talabalarning o'rtacha bahosi: {ortacha_baho:.2f}")
    print(f"Talabalarning o'rtacha davomati: {ortacha_davomat:.2f}")

    # 5. GROUPBY ORQALI GURUHLASH
    print("\n5. GROUPBY ORQALI GURUHLASH")

    guruh_natijalari = (
        df.groupby("Guruh", as_index=False)
          .agg(
              Talabalar_soni=("Ism", "count"),
              Ortacha_baho=("Baho", "mean"),
              Ortacha_davomat=("Davomat", "mean")
          )
    )

    print("Guruhlar bo'yicha tahlil:")
    print(guruh_natijalari.to_string(index=False))

    fan_natijalari = df.groupby("Fan")["Baho"].mean()
    print("\nFanlar bo'yicha o'rtacha baho:")
    print(fan_natijalari.to_string())

    # 6. BO'SH QIYMATLARNI ANIQLASH
    print("\n6. BO'SH QIYMATLARNI ANIQLASH")

    bosh_qiymatlar = df.isna().sum()
    print("Har bir ustundagi bo'sh qiymatlar soni:")
    print(bosh_qiymatlar.to_string())

    # Tahlil uchun bo'sh baho va davomatlarni ustun medianasi bilan to'ldirish
    df_filled = df.copy()
    for ustun in ["Baho", "Davomat"]:
        df_filled[ustun] = df_filled[ustun].fillna(
            df_filled[ustun].median()
        )

    print("\nBo'sh qiymatlar median qiymat bilan to'ldirilgandan keyin:")
    print(df_filled.to_string(index=False))

    # 7. TAKRORIY YOZUVLARNI TOZALASH
    print("\n7. TAKRORIY YOZUVLARNI TOZALASH")

    takrorlar_soni = df_filled.duplicated().sum()
    print(f"Takroriy qatorlar soni: {takrorlar_soni}")

    df_clean = df_filled.drop_duplicates().reset_index(drop=True)
    print("Takroriy yozuvlar olib tashlangan yakuniy DataFrame:")
    print(df_clean.to_string(index=False))

    # Tozalangan ma'lumotlarni alohida CSV faylga saqlash
    df_clean.to_csv(output_csv, index=False, encoding="utf-8-sig")
    print(f"\nTozalangan ma'lumotlar saqlandi: {output_csv.name}")

    print("\n" + "=" * 70)
    print("XULOSA")
    print("Pandas yordamida DataFrame yaratish, CSV bilan ishlash,")
    print("filtrlash, o'rtacha qiymat, GroupBy, bo'sh qiymatlarni")
    print("aniqlash va takroriy yozuvlarni tozalash bajarildi.")
    print("Amaliy mashg'ulot muvaffaqiyatli yakunlandi.")
    print("=" * 70)


if __name__ == "__main__":
    main()
