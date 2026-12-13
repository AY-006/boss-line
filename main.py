import os

TEXT = (
    "Per my last email, which you clearly didn't read before scheduling "
    "this meeting about the email, the answer was already in paragraph one."
)


def main():
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
