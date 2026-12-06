import sqlite3

# データベースに接続
conn = sqlite3.connect("b2b_companies.db")
cursor = conn.cursor()

print("=== 1. 業界ごとの平均比較 ===")
cursor.execute("""
SELECT 
    industry,
    COUNT(*) AS company_count,
    ROUND(AVG(overseas_ratio), 1) AS avg_overseas_ratio,
    ROUND(AVG(profit_margin), 1) AS avg_profit_margin
FROM companies
GROUP BY industry
""")
for row in cursor.fetchall():
    print(f"業界: {row[0]} | 企業数: {row[1]}社 | 平均海外売上比率: {row[2]}% | 平均純利益率: {row[3]}%")

print("\n=== 2. 純利益率が高い順ランキング（トップ5） ===")
cursor.execute("""
SELECT name, industry, overseas_ratio, profit_margin
FROM companies
ORDER BY profit_margin DESC
LIMIT 5
""")
for row in cursor.fetchall():
    print(f"{row[0]} ({row[1]}): 海外比率 {row[2]}% / 純利益率 {row[3]}%")

print("\n=== 3. 海外売上比率70%以上の企業一覧 ===")
cursor.execute("""
SELECT name, industry, overseas_ratio, net_income_oku, profit_margin
FROM companies
WHERE overseas_ratio >= 70.0
ORDER BY overseas_ratio DESC
""")
for row in cursor.fetchall():
    print(f"{row[0]} ({row[1]}): 海外比率 {row[2]}% | 純利益 {row[3]}億円 (利益率 {row[4]}%)")

conn.close()