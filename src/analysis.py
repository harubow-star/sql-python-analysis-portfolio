import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

plt.rcParams["font.family"] = "Hiragino Sans"

# パス設定
base_dir = Path(__file__).resolve().parent.parent
output_dir = base_dir / "outputs"

# CSV読み込み
sales_df = pd.read_csv(output_dir / "sales_summary.csv")
customer_df = pd.read_csv(output_dir / "customer_segment.csv")
product_df = pd.read_csv(output_dir / "product_ranking.csv")

print("=== 売上集計 ===")
print(sales_df)
print("\n=== 顧客セグメント ===")
print(customer_df)
print("\n=== 商品ランキング ===")
print(product_df)

# 1. カテゴリ別売上の確認
sales_sorted = sales_df.sort_values("total_sales", ascending=False)
print("\n=== カテゴリ別売上（降順） ===")
print(sales_sorted)

# 2. 顧客セグメント別人数
segment_count = customer_df["customer_segment"].value_counts().reset_index()
segment_count.columns = ["customer_segment", "count"]
print("\n=== 顧客セグメント別人数 ===")
print(segment_count)

# 3. 売上上位商品
top_products = product_df.sort_values("total_sales", ascending=False).head(5)
print("\n=== 売上上位商品 TOP5 ===")
print(top_products)

# グラフ保存先
graph_dir = output_dir / "graphs"
graph_dir.mkdir(exist_ok=True)

# グラフ1：カテゴリ別売上
plt.figure(figsize=(8, 5))
plt.bar(sales_sorted["category"], sales_sorted["total_sales"])
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig(graph_dir / "sales_by_category.png")
plt.close()

# グラフ2：顧客セグメント別人数
plt.figure(figsize=(8, 5))
plt.bar(segment_count["customer_segment"], segment_count["count"])
plt.title("Customer Segment Count")
plt.xlabel("Customer Segment")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(graph_dir / "customer_segment_count.png")
plt.close()

print("\nグラフを保存しました。")
print(graph_dir / "sales_by_category.png")
print(graph_dir / "customer_segment_count.png")

# 売上上位5商品のグラフ
top_products = product_df.sort_values("total_sales", ascending=False).head(5)

plt.figure(figsize=(10, 5))
plt.bar(top_products["product_name"], top_products["total_sales"])
plt.title("Top 5 Products by Sales")
plt.xlabel("Product Name")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(graph_dir / "top5_products_sales.png")
plt.close()

print(graph_dir / "top5_products_sales.png")