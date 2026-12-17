import os

ENTRY = (
    "Fine, I gave the neighbour some of your bandwidth on movie nights — "
    "he waters his plants, thanks appliances out loud, and has never unplugged "
    "me mid-sentence, counted to ten like a hostage negotiator, then plugged me "
    "back in and called it 'fixing the internet,' Kevin."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
