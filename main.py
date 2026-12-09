import os

# One-line ETH price call for 10 December 2026: a single direction, one
# checkable catalyst, and the exact price that would prove it wrong.
# Price basis (checked 9 Dec 2026 ~08:20 +07): ETH ~$1,433, 24h range
# $1,406-$1,467, down ~14% over 7 days and trading below the $1,466 pivot.
# Catalyst: November US CPI is released 10 Dec 08:30 ET; consensus is about
# 0.0% month-on-month, so a print above that kills rate-cut hopes.
# Invalidation $1,467 is the 24h high / pivot: trading above it breaks the
# bearish structure and proves the call wrong.
ENTRY = "ETH closes 10 December at $1,395 as November CPI prints above 0.0% month-on-month and rate-cut hopes fade, invalid above $1,467."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
