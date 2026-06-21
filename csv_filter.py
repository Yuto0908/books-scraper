import csv

def filter_csv(input_file, output_file, columns):
    """指定した列だけ抽出して新しいCSVに保存する"""

    with open(input_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # 指定列だけ抽出
    filtered = [{col: row[col] for col in columns if col in row} for row in rows]

    # 出力
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(filtered)

# 実行例
filter_csv("input.csv", "output.csv", ["name", "age"])
