# Katta ma'lumotlar bilan ishlash — amaliy topshiriqlar

**Talaba:** Samandar Qobilmurodov  |  **Guruh:** S210-22  |  **Fan:** Big Data (Katta ma'lumotlar bilan ishlash. OLAP)

Repository'da fanning 6 ta amaliy mashg'uloti joylashgan. Har bir papkada bajarilgan ish va o'z `README.md` fayli bor.

| № | Papka | Mavzu | Asosiy fayl |
|---|---|---|---|
| 1 | [01_Excel](01_Excel) | Excel'da ma'lumotlarni qayta ishlash | `1-amaliyot_Excel_Samandar_Qobilmurodov.xlsx` |
| 2 | [02_Python](02_Python) | Python asoslari | `2-amaliyot_python_Samandar_Qobilmurodov.ipynb` |
| 3 | [03_Pandas](03_Pandas) | Pandas bilan ma'lumotlarni tahlil qilish | `3-amaliyot_pandas_Samandar_Qobilmurodov.ipynb` |
| 4 | [04_OLAP_1](04_OLAP_1) | PySpark: ma'lumotni yuklash, CSV va Parquet taqqoslash | `BD1_Qobilmurodov.ipynb` |
| 5 | [05_OLAP_2](05_OLAP_2) | PySpark: tozalash va kunlik paketlar (SHA-256) | `BD2_Qobilmurodov.ipynb` |
| 6 | [06_OLAP_3](06_OLAP_3) | Yulduz sxema: fakt va o'lchov jadvallari | `BD3_Qobilmurodov.ipynb` |

## OLAP mashg'ulotlari (4–6) ketma-ketligi
Uchta OLAP mashg'uloti bir keys ("Ishonchli savdo tahlili platformasi", Online Retail II dataseti, ~1,07 mln qator) ustida ketma-ket bajariladi. Har birining natijasi keyingisiga kiruvchi ma'lumot bo'ladi:

```
BD1: yuklash → parquet/retail  →  BD2: tozalash → clean/  →  BD3: yulduz sxema → warehouse/
```

## Ishga tushirish
- 01–03: Excel va Jupyter/Google Colab'da ochiladi.
- 04–06: Google Colab'da (*Runtime → Run all*) va Google Drive'ga ulanib ishga tushiriladi, ketma-ketlikda: avval BD1, keyin BD2, keyin BD3.

## Eslatma
Katta hajmli ma'lumot fayllari (dataset, Parquet papkalari) repository'ga qo'yilmagan. Ular Google Drive'da (`MyDrive/TrustLedger/`) saqlanadi va notebooklarni ishga tushirganda qayta hosil bo'ladi.
