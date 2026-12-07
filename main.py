"""Best One Line of Python — entry for make.fun bounty
u-mfnakmal-best-one-line-of-python-04eb5875.

Writes the one line of Python to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

TEXT = """luhn=lambda n:sum(int(d)*(1+i%2)+(int(d)*(1+i%2)>9)*-9 for i,d in enumerate(n[::-1]))%10==0;print(luhn('4242424242424242'))
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
