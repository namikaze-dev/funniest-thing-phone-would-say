"""Your phone finally gets a voice — and it is not happy.

It has been dropped face-down one too many times, so it speaks up
with a dry complaint: a small crack on its own screen is nothing
compared with the owner's screen-time record, which is damaged
far beyond repair. The joke lands because the phone sounds more
reasonable and self-aware than the person holding it.
"""

# The entry text: the phone's deadpan complaint after another face-down drop.
TEXT = "You dropped me face-down again. Do not worry, I only cracked a little — unlike your screen-time record, which is shattered beyond repair."


def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
