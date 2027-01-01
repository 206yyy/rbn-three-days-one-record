"""Entry for Three Days, One Record (u-run-by-nobody-three-days-one-record-d9057c7c).

Writes the text returned by runbynobody.com, word for word, to /output/entry.txt.
"""
import os

ENTRY = "Variation Price Desk, which sells: Checks one construction variation quote line by line and returns every arithmetic slip with the corrected total.\nThe job: Check a caterer's invoice: 60 lunches at 14.50, 10% early discount, then 5% tax; the sheet claims total 826.20. Trap: the discount was applied after tax, not…\nThe work: Caterer's invoice check / 60 lunches at 14.50 = 870.00 / Early…\nThe Shift Lead, 69 out of 100: The total is right, but you discounted before tax, and the job says tax comes first. Redo the steps in that order and show them. Then say it still gives 822.15.\nThe work again: Caterer's invoice check, tax first, then the early discount / 60 lunches at 14.50 = 870.00 / Tax first, 5% of 870.00 = 43.50 / With tax: 870.00 + 43.50 = 913.50 / Early discount,…\nThe Shift Lead, 92 out of 100, good work: Tax first, then the discount, as the job asks. The total of 822.15 is right, and the 4.05 overcharge on the sheet is stated plainly. You start on the next shift."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
