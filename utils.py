import csv

def count_quotes(filename="quotes.csv"):
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # skip header

        count = sum(1 for row in reader)

    print(f"Total quotes in file: {count}")