# 4-amaliy mashg'ulot — OLAP 1

**Talaba:** Samandar Qobilmurodov  |  **Guruh:** S210-22

**Mavzu:** Katta hajmdagi ma'lumotni Google Colab'da PySpark yordamida yuklash va Parquet formatiga o'tkazish.

**Keys:** "Ishonchli savdo tahlili platformasi" — Online Retail II dataseti (2009–2011, UCI).

## Fayllar
| Fayl | Tavsif |
|---|---|
| `BD1_Qobilmurodov.ipynb` | Natijalari bilan notebook (14 qadam) |
| `dataset_hash.txt` | Dataset arxivining SHA-256 hashi (Blockchain fani uchun) |

## Bajarilgan ishlar
- Google Drive ulandi, `TrustLedger/` ichida `raw`, `parquet`, `meta` papkalari yaratildi.
- Excel'ning ikkala varag'i birlashtirilib, CSV'ga o'tkazildi.
- CSV Spark'da o'qildi (`inferSchema`), ustun nomlari tartibga keltirildi.
- Ma'lumot Parquet formatida saqlandi, CSV va Parquet hajmi va o'qish tezligi taqqoslandi.
- Spark SQL bilan mamlakatlar bo'yicha tushum TOP-10 (1-o'rinda United Kingdom).
- Dataset arxivi SHA-256 hashi hisoblanib, `meta/dataset_hash.txt` ga yozildi.

## Natijalar
| Ko'rsatkich | Qiymat |
|---|---|
| Qatorlar soni | 1 067 371 |
| CSV hajmi | 90,5 MB |
| Parquet hajmi | 6,9 MB (13,1 barobar kichik) |
| CSV o'qish vaqti (1-/2-marta) | 4,38 s / 3,68 s |
| Parquet o'qish vaqti (1-/2-marta) | 0,76 s / 0,54 s |

## Eslatma
Dataset va Parquet fayllari hajmi katta bo'lgani uchun repository'ga qo'yilmagan. Notebook ularni o'zi yuklaydi va `MyDrive/TrustLedger/` ichida saqlaydi.
