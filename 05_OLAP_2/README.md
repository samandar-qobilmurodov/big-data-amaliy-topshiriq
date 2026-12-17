# 5-amaliy mashg'ulot — OLAP 2

**Talaba:** Samandar Qobilmurodov  |  **Guruh:** S210-22

**Mavzu:** Katta hajmdagi ma'lumotni PySpark'da tozalash va kunlik savdo paketlariga ajratish.

**Oldingi mashg'ulotdan kerak:** BD1 natijasi (`TrustLedger/parquet/retail`).

## Fayllar
| Fayl | Tavsif |
|---|---|
| `BD2_Qobilmurodov.ipynb` | Natijalari bilan notebook (14 qadam) |
| `daily_hashes.csv` | Kunlik paketlar ro'yxati: `date`, `rows`, `revenue`, `sha256` (604 qator) |

## Bajarilgan ishlar
- Tozalash tartibi: mijozi noma'lum qatorlarni olib tashlash → bekor qilingan (`C`) va noto'g'ri (`Quantity`, `Price` ≤ 0) qatorlarni olib tashlash → dublikatlarni olib tashlash.
- Ustun turlari to'g'rilandi, `Revenue` va `SaleDate` hosila ustunlari qo'shildi.
- Tozalash hisoboti jadvali tuzildi.
- Ma'lumot `partitionBy("SaleDate")` bilan kunlar bo'yicha saqlandi (`clean/`).
- Har kunlik paket uchun SHA-256 hash hisoblandi (qatorlar to'liq tartiblanadi, shuning uchun hash barqaror).
- Kunlik tushum grafigi chizildi.

## Natijalar
| Ko'rsatkich | Qiymat |
|---|---|
| Boshlang'ich qatorlar | 1 067 371 |
| Toza qatorlar | 779 425 (73,0%) |
| Kunlik paketlar | 604 |
| Jami tushum | 17 374 804,25 |
| Eng yuqori kunlik tushum | 2011-12-09: 184 347,66 |

## Eslatma
`clean/` papkasi (604 ta kunlik papka) hajmi katta bo'lgani uchun repository'ga qo'yilmagan. U `MyDrive/TrustLedger/clean/` ichida saqlanadi va BD3 uchun kiruvchi ma'lumot bo'ladi.
