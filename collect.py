import sys, csv, os
from capture import features

label = sys.argv[1] if len(sys.argv) > 1 else ""
if label not in ("normal", "attack"):
    sys.exit("Use: python collect.py normal   OR   python collect.py attack")

new = not os.path.exists("data.csv")
with open("data.csv", "a", newline="") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["packets", "syn", "ports", "label"])
    for i in range(40):
        row = features()
        w.writerow(row + [label])
        f.flush()
        print(i + 1, row, label)
