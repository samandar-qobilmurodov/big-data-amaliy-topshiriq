"""
4-amaliy mashg'ulot — OLAP 1: PySpark yordamida ma'lumotlarni yuklash va saqlash
Talaba: Samandar Qobilmurodov

README.md talablariga muvofiq:
1. CSV ma'lumotlarini yuklash
2. PySpark bilan ishlash
3. Parquet formatida saqlash
4. SHA-256 hash hisoblash
5. Natijalarni tekshirish

Ishga tushirish:
    pip install pyspark
    python 4-amaliyot_OLAP1_PySpark_Samandar_Qobilmurodov.py

Talab: kompyuterda Java (JDK) o'rnatilgan bo'lishi kerak.
CSV fayl ushbu Python skripti bilan bir papkada joylashgan bo'lishi kerak.
"""

from pathlib import Path
import hashlib
import sys

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum, count


def sha256_file(file_path: Path) -> str:
    """Faylning SHA-256 xesh qiymatini bloklar orqali hisoblaydi."""
    digest = hashlib.sha256()
    with file_path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    project_dir = Path(__file__).resolve().parent
    csv_path = project_dir / "olap1_savdo_malumotlari.csv"
    parquet_path = project_dir / "olap1_parquet_natija"
    hash_report_path = project_dir / "olap1_sha256.txt"

    print("=" * 72)
    print("4-AMALIY MASHG'ULOT — OLAP 1 / PYSPARK")
    print("Talaba: Samandar Qobilmurodov")
    print("=" * 72)

    # 1. CSV MA'LUMOTLARINI YUKLASH
    print("\n1. CSV MA'LUMOTLARINI YUKLASH")
    if not csv_path.exists():
        raise FileNotFoundError(
            f"CSV fayl topilmadi: {csv_path.name}. "
            "CSV faylni Python skripti bilan bir papkaga joylashtiring."
        )

    source_hash = sha256_file(csv_path)
    print(f"CSV fayl: {csv_path.name}")
    print(f"CSV SHA-256: {source_hash}")

    # 2. PYSPARK BILAN ISHLASH
    print("\n2. PYSPARK BILAN ISHLASH")
    spark = (
        SparkSession.builder
        .appName("OLAP1_PySpark_Samandar_Qobilmurodov")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "2")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")

    try:
        df = (
            spark.read
            .option("header", True)
            .option("inferSchema", True)
            .option("encoding", "UTF-8")
            .csv(str(csv_path))
        )

        print("CSV fayldan o'qilgan ma'lumotlar:")
        df.show(truncate=False)
        print("Ma'lumotlar sxemasi:")
        df.printSchema()

        row_count = df.count()
        print(f"Jami yozuvlar soni: {row_count}")

        # Qo'shimcha tahlil: kategoriya bo'yicha savdo summasi
        print("\nKategoriya bo'yicha savdo summasi:")
        (
            df.withColumn("savdo_summa", col("miqdor") * col("narx"))
              .groupBy("kategoriya")
              .agg(spark_sum("savdo_summa").alias("jami_savdo"))
              .orderBy(col("jami_savdo").desc())
              .show(truncate=False)
        )

        # 3. PARQUET FORMATIDA SAQLASH
        print("\n3. PARQUET FORMATIDA SAQLASH")
        if parquet_path.exists():
            import shutil
            shutil.rmtree(parquet_path)

        df.write.mode("overwrite").parquet(str(parquet_path))
        print(f"Parquet ma'lumotlari saqlandi: {parquet_path.name}")

        # 4. SHA-256 HASH HISOBLASH
        print("\n4. SHA-256 HASH HISOBLASH")
        parquet_files = sorted(
            path for path in parquet_path.rglob("*")
            if path.is_file() and path.suffix == ".parquet"
        )

        if not parquet_files:
            raise RuntimeError("Parquet fayllari yaratilmadi.")

        hash_lines = [
            f"CSV fayl: {csv_path.name}",
            f"CSV SHA-256: {source_hash}",
            "",
            "Parquet fayllari SHA-256:"
        ]

        for parquet_file in parquet_files:
            file_hash = sha256_file(parquet_file)
            relative_name = parquet_file.relative_to(project_dir)
            hash_lines.append(f"{relative_name}: {file_hash}")
            print(f"{relative_name}")
            print(f"SHA-256: {file_hash}")

        hash_report_path.write_text("\n".join(hash_lines) + "\n", encoding="utf-8")
        print(f"Hash hisoboti saqlandi: {hash_report_path.name}")

        # 5. NATIJALARNI TEKSHIRISH
        print("\n5. NATIJALARNI TEKSHIRISH")
        parquet_df = spark.read.parquet(str(parquet_path))
        parquet_count = parquet_df.count()

        print(f"CSV dagi yozuvlar soni: {row_count}")
        print(f"Parquet dagi yozuvlar soni: {parquet_count}")

        # Satrlar soni, ustunlar va sxema mosligini tekshirish
        same_columns = df.columns == parquet_df.columns
        same_schema = df.schema == parquet_df.schema
        same_count = row_count == parquet_count

        # Ma'lumotlar mazmunini ham ikki tomondan solishtirish
        csv_only = df.exceptAll(parquet_df).count()
        parquet_only = parquet_df.exceptAll(df).count()
        same_data = csv_only == 0 and parquet_only == 0

        print(f"Ustunlar mosligi: {'OK' if same_columns else 'XATO'}")
        print(f"Sxema mosligi: {'OK' if same_schema else 'XATO'}")
        print(f"Yozuvlar soni mosligi: {'OK' if same_count else 'XATO'}")
        print(f"Ma'lumotlar mazmuni mosligi: {'OK' if same_data else 'XATO'}")

        if not all([same_columns, same_schema, same_count, same_data]):
            raise AssertionError("Parquet natijasini tekshirish muvaffaqiyatsiz tugadi.")

        print("\n" + "=" * 72)
        print("NATIJA: BARCHA TEKSHIRUVLAR MUVAFFAQIYATLI YAKUNLANDI.")
        print("CSV yuklandi, PySpark orqali qayta ishlandi, Parquet'ga saqlandi,")
        print("SHA-256 xeshlari hisoblandi va natijalar qayta tekshirildi.")
        print("=" * 72)

    finally:
        spark.stop()


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"\nXATOLIK: {error}", file=sys.stderr)
        raise
