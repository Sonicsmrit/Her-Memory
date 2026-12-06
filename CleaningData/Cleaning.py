from pathlib import Path
import re

SCRIPT_DIR = Path(__file__).resolve().parent

RAW_DIR = SCRIPT_DIR / "Raw"

CLEANED_DIR = SCRIPT_DIR / "Cleaned"

def OnlyQuotes(name):

    Cleaned_text = []

    with open(f"{RAW_DIR}/{name}.txt", "r", encoding="UTF-8") as txt:
        for i in txt.readlines():

            if i.startswith('"'):
                i = re.sub(r"\[Footnotes \d+\]", "", i)

                if re.search(r"[A-Za-z0-9+/]{30,}", i):
                    continue

                Cleaned_text.append(i.strip().strip('"'))

    print(Cleaned_text)

    with open(f"{CLEANED_DIR}/{name}_cleaned.txt", "a+") as f:
        for i in Cleaned_text:
            f.write(i)
            f.write("\n")
