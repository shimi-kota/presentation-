import csv
import sqlite3

# 1. SQLiteデータベースを作成（接続）
conn = sqlite3.connect("b2b_companies.db")
cursor = conn.cursor()

# 2. すでにテーブルがあれば消して作り直す
cursor.execute("DROP TABLE IF EXISTS companies")

# 3. テーブル（表の枠組み）を作成
cursor.execute("""
CREATE TABLE companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    industry TEXT,
    overseas_ratio REAL,
    sales_oku REAL,
    net_income_oku REAL,
    profit_margin REAL
)
""")

# 4. b2b_data.csv を読み込んでデータベースに登録
with open("b2b_data.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute("""
        INSERT INTO companies (name, industry, overseas_ratio, sales_oku, net_income_oku, profit_margin)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            row["name"],
            row["industry"],
            float(row["overseas_ratio"]),
            float(row["sales_oku"]),
            float(row["net_income_oku"]),
            float(row["profit_margin"])
        ))

# 5. 保存して閉じる
conn.commit()
conn.close()

print("データベース b2b_companies.db の作成が完了しました！")