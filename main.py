def main() -> None:
    with open("letter.txt", encoding="utf-8") as fh:
        letter = fh.read()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(letter)
    except OSError:
        print(letter)


if __name__ == "__main__":
    main()
