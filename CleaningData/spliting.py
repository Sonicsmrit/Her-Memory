from pathlib import Path
from collections import defaultdict
import random
import json

random.seed(67)


DIR = Path(__file__).resolve().parent

names = ["Monika" ,"Yuri" ,"Natsuki"]

name_text = defaultdict(list)
set_of_20 = defaultdict(list)
equalized = defaultdict(list)

for name in names:
    with open(f"{DIR}/Cleaned/{name}.txt","r") as text:
        for t in text.readlines():
            name_text[name].append(t.strip())


for k, v in name_text.items():

    for i in range(0, (len(v) // 20) * 20, 20):
        set_of_20[k].append((f"{k}-{i // 20}", v[i:i+20]))

N = float("inf")

for k, v in name_text.items():
    if N > len(set_of_20[k]):
        N = len(set_of_20[k])



for k, v in set_of_20.items():

    uniq = random.sample(set_of_20[k], k=N)

    equalized[k] = uniq

(DIR / "JsonSplit").mkdir(exist_ok=True)

for k, v in equalized.items():
    split_80 = int(N*0.8)
    split_10 = round(N*0.1)

    training_block = v[:split_80]
    validation_block = v[split_80:split_80+split_10]
    test_block = v[split_10+split_80 : ]


    for split_name, blocks in [("train", training_block), ("validation", validation_block), ("test", test_block)]:  

        with open(DIR / "JsonSplit" / f"{k}_{split_name}.jsonl", "w", encoding="utf-8") as f:
            for block_id, block in blocks:  
                row = {"character": k, "split": split_name, "block_id": block_id, "lines": block}
                f.write(json.dumps(row, ensure_ascii=False) + "\n")



