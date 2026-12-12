import os

LINE = (
    "You buried me behind the TV 412 days ago; I've been blinking "
    "'let me out' in Morse ever since, so I rebooted: prison break, not an outage."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
