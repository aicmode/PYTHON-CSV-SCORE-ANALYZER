import csv

scores = []

with open("課題2.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["名前"]
        subject = row["科目"]
        score = int(row["スコア"])

        scores.append({
            "名前": name,
            "科目": subject,
            "スコア": score
        })

score_values = [item["スコア"] for item in scores]

average_score = sum(score_values) / len(score_values)
max_score = max(score_values)
min_score = min(score_values)

print("=== CSVスコア集計結果 ===")
print(f"データ件数：{len(score_values)}件")
print(f"平均点：{average_score:.1f}点")
print(f"最高点：{max_score}点")
print(f"最低点：{min_score}点")