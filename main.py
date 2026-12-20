import os

ENTRY = "I barked at the delivery man for six minutes until he left the package. I have signed for it. You're welcome."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"{len(ENTRY)} characters")

if __name__ == "__main__":
    main()
