from pathlib import Path
import re
import random
from collections import Counter
SCRIPT_DIR = Path(__file__).resolve().parent
CLEANED_DIR = SCRIPT_DIR / "Cleaned"

pattern = re.compile(r'^(m|n|y|s)(?:\s+\w+)?\s+"(.*)')
lines = []

for path in sorted(Path("scripts_out").glob("*.rpy")):
    with open(path, encoding="UTF-8") as f:
        for line in f:
            match = pattern.match(line.strip())
            if match:
                speaker, text = match.groups()
                lines.append((path.name, speaker, text))

by_speaker = {"m": [], "y": [], "n": [], "s": []}

for file_name, speaker, text in lines:
    text = re.sub(r"\{.*?\}", "", text).strip().rstrip('"')

    text = text.replace('\\"', '"').replace("\\'", "'").replace("\\n", " ")
    text = text.rstrip("\\").strip()

    text = text.replace("[currentuser]", "[player]").replace("[persistent.playername]", "[player]")

    if re.search(r"[A-Za-z0-9+/]{30,}", text):
        continue

    if any(t != "[player]" for t in re.findall(r"\[[^\]]*\]", text)):
        continue


    if not text or re.search(r"(.)\1{5,}", text):
        continue

    by_speaker[speaker].append(text)

for k in by_speaker:
    by_speaker[k] = list(dict.fromkeys(by_speaker[k]))

for name, val in by_speaker.items():
    print(name, len(val))
    print(random.sample(val, 5))

names = {"m": "Monika", "y": "Yuri", "n": "Natsuki", "s": "Sayori"}

for k, v in by_speaker.items():
    with open(f"{CLEANED_DIR}/{names[k]}.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(t for t in v if len(t)>1))