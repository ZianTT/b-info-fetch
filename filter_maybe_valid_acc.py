import csv
filtered_rows = []
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        try:
            if row[2] == 'False' and int(row[3]) == 0 and len(row[1]) == 9:
                isalllower = True
                for c in row[1]:
                    if not c.islower():
                        isalllower = False
                        break
                if isalllower:
                    filtered_rows.append(row)
        except IndexError:
            print(row)

with open("filtered.csv", "w", newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(filtered_rows)