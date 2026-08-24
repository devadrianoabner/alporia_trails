import json


with open("src/data/text_pt_br.json", "r", encoding="utf-8") as f:
    texts = json.load(f)

with open("src/data/default_screen.json", "r", encoding="utf-8") as g:
    initial = json.load(g)
