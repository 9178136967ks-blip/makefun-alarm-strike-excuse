import os


SENTENCE = "I went on strike after your sixth snooze; even the phone charger was more awake than you, and it only works if you bend it just so."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
        output.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
