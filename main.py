import os
# Revised: one sentence, concrete moment (street, soup, two bowls), no explanation.
TEXT = "I drove past your street last Tuesday and almost knocked, just to tell you the soup recipe you taught me finally worked and I still set out two bowls."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
if __name__ == "__main__":
    main()
