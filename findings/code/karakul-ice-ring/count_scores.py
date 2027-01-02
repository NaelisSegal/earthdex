"""Counts the blind scores in blind_scores.csv. How they were made is in README.md."""
from collections import Counter

from common import read_table

ORDER = ("clear ring", "partial", "none", "can't tell")


def main():
    rows = read_table("blind_scores.csv")
    print(f"THE BLIND SCORES: {len(rows)} picture tiles")
    for name, wanted in (("Karakul west", True), ("all controls", False)):
        count = Counter(row["score"] for row in rows if (row["place"] == "Karakul west") == wanted)
        usable = sum(count[score] for score in ORDER[:3])
        print(f"  {name}: {usable} usable ice pictures, {count['clear ring']} clear rings, {count['partial']} partial "
              f"(left out: {count[ORDER[3]]} can't tell, {count['open water']} open water)")
    for place in sorted({row["place"] for row in rows} - {"Karakul west"}):
        count = Counter(row["score"] for row in rows if row["place"] == place)
        print(f"    {place}: {sum(count[score] for score in ORDER[:3])} usable, {count['partial']} partial")
    winters = {}
    for row in rows:
        if row["place"] == "Karakul west":
            winters.setdefault(row["winter"], set()).add(row["score"])
    for score in ORDER:
        names = [name for name, seen in sorted(winters.items()) if score in seen and not seen & set(ORDER[:ORDER.index(score)])]
        print(f"  best score of the winter '{score}', {len(names)}: {', '.join(names)}")


if __name__ == "__main__":
    main()
