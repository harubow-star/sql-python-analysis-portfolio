# SQL & Python EC Analysis Portfolio

## 概要
ECサイトの購買データを想定し、SQLとPythonを用いて売上・顧客・商品分析を行ったポートフォリオです。  
SQLでデータ抽出・集計を行い、その結果をPythonで再集計・可視化し、改善提案まで整理しました。

## 使用技術
- SQLite
- SQL
- Python
- pandas
- matplotlib
- GitHub

## 分析テーマ

### SQL分析
- 売上集計
- 顧客セグメント分析
- 商品ランキング
- リピート顧客分析
- 未購入顧客分析
- カテゴリ別ランキング

### Python分析
- CSV読み込み
- 再集計
- 可視化
- 改善提案整理

## 主な分析結果
- 高単価カテゴリが売上を牽引している可能性を確認
- 顧客を購入金額ベースでセグメント分け
- 売上上位商品を可視化し、主力商品を特定
- 未購入顧客・リピート顧客を抽出し、施策対象を整理

## 改善提案例
- 優良顧客向けの継続購入施策
- 低単価商品のセット販売による客単価向上
- 未購入顧客向けの初回購入促進施策
- 主力商品依存を避けるための次点商品の育成

## ファイル構成
- `schema.sql` : テーブル定義
- `sample_data.sql` : サンプルデータ
- `queries/` : SQL分析クエリ
- `src/analysis.py` : Python分析コード
- `outputs/` : CSV出力・グラフ
- `analysis.md` : 分析メモと考察

## 実行手順

### 1. SQLite DB作成
```bash
sqlite3 portfolio.db

### 2. テーブルとデータ投入
.read schema.sql
.read sample_data.sql

### 3. SQL分析結果をCSV出力
.mode csv
.headers on
.output outputs/sales_summary.csv
.read queries/01_sales_summary.sql
.output outputs/customer_segment.csv
.read queries/02_customer_segment.sql
.output outputs/product_ranking.csv
.read queries/03_product_ranking.sql
.output stdout
.exit

### 4. Python分析実行
python3 src/analysis.py

### 今後の改善
データ量を増やして分析精度を高める
月別売上推移やRFM分析を追加する
ダッシュボード化する