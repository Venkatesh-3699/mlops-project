import csv

amounts = []

with open("creditcard.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        amount = float(row["Amount"])
        amounts.append(amount)

print("Total transactions:", len(amounts))
print(amounts[:5])
print(min(amounts))
print(max(amounts))
print(set(amounts))


