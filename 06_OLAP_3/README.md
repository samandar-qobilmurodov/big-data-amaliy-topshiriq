# 6-amaliy mashg'ulot — OLAP 3

**Talaba:** Samandar Qobilmurodov  |  **Guruh:** S210-22

**Mavzu:** Ma'lumotlar omborida yulduz sxemani (star schema) loyihalash: fakt va o'lchov jadvallarini qurish.

**Oldingi mashg'ulotdan kerak:** BD2 natijasi (`TrustLedger/clean/`).

## Fayllar
| Fayl | Tavsif |
|---|---|
| `BD3_Qobilmurodov.ipynb` | Natijalari bilan notebook (14 qadam) |
| `yulduz_sxema.png` | Yulduz sxema rasmi |

![Yulduz sxema](yulduz_sxema.png)

## Ombor tuzilishi
| Jadval | Turi | Kalit | Qatorlar |
|---|---|---|---|
| `fact_sales` | Fakt | — (`date_key`, `product_key`, `customer_key`, `country_key` tashqi kalitlar) | 779 425 |
| `dim_date` | O'lchov | `date_key` (yyyymmdd, int) | 604 |
| `dim_product` | O'lchov | `product_key` | 4 631 |
| `dim_customer` | O'lchov | `customer_key` | 5 878 |
| `dim_country` | O'lchov | `country_key` (mintaqa: UK / EU / Boshqa) | 41 |

## Bajarilgan ishlar
- Toza ma'lumot o'qildi, qatorlar soni BD2 natijasi bilan solishtirildi.
- To'rtta o'lchov jadvali qurildi, har birida kalit takrorlanmasligi tekshirildi.
- Fakt jadvali o'lchovlar bilan `join` qilib yig'ildi: qatorlar soni `clean` bilan teng (779 425).
- Yaxlitlik tekshiruvi: fakt jadvalida bo'sh kalit yo'q (barcha natijalar 0).
- Ombor 5 ta Parquet jadvali sifatida saqlandi (`warehouse/`).
- Yulduz sxema ustida so'rov: yil va mintaqa bo'yicha tushum, jami tushum `clean` dagi bilan bir xil.
- Savollarga javoblar va OLAP amallari bo'yicha uy vazifasi notebook oxirida.

## Eslatma
Ombor fayllari (`warehouse/`) repository'ga qo'yilmagan, ular `MyDrive/TrustLedger/warehouse/` ichida saqlanadi.
