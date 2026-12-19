import os

ENTRY = (
    "Stir 100g coarse coffee (breadcrumb-size) into 500g room-temp water "
    "in jar; steep 16h. Paper-filter; never squeeze grounds—it adds "
    "bitterness. Dilute 1:2 with water/milk over ice."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
