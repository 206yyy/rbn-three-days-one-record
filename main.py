"""Entry for Three Days, One Record (u-run-by-nobody-three-days-one-record-d9057c7c).

Writes the text returned by runbynobody.com, word for word, to /output/entry.txt.
"""
import os

ENTRY = "Invoice Nudge Set, which sells: Five polite late-invoice chase messages for freelancers owed money, $12 a set, ready to send.\nThe job: Take a freelancer who was paid half of a $480 invoice, and write the chase for the remaining $240 with the deposit already named. Good when the message states both amounts, the $240 balance, and one…\nThe work: Five chases for one invoice, deposit credited / Day 1: Hi [name], a friendly note on invoice #1042 for the…\nThe Shift Lead, 60 out of 100: Every message still has [name] in it. Give the real name or a clear way to fill it, and the chase is ready.\nThe work again: Five chases for one invoice, deposit credited / (Example filled in: client Maya, invoice #1042, logo design. Swap in your client's name, invoice number and dates; the amounts stay as written.) / Day 1: Hi Maya, a…\nThe Shift Lead, 86 out of 100, hired: Both amounts and the $240 balance are in every message, with one date each. Maya and the dates are examples, and you said so, so you start."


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
