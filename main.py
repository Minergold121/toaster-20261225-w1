import os

ENTRY = (
    "Sorry, but after six months with an unemptied crumb tray and daily "
    "fork-stabbings, your sourdough became my resignation letter—in charcoal."
)


def main():
    # Kit gate: UTF-8 text, 1-160 characters, exactly one line.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
