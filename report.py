import csv




def load(path="data/sales.csv"):
    with open(path) as f:
        return list(csv.DictReader(f))


def revenue(rows):
    return round(sum(int(r["units"]) * float(r["price"]) for r in rows), 2)

def top_region(rows):
    return max(rows, key=lambda r: int(r["units"]) * float(r["price"]))
["region"]


if __name__ == "__main__":
    rows = load()
    print("Total revenue:", revenue(rows))
    print("Top region:", top_region(rows))
