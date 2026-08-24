import json


_texts = {}
_current_language = "pt_br"


def load_language(lang: str) -> None:
    global _current_language
    _current_language = lang
    with open(f"src/data/text_{lang}.json", "r", encoding="utf-8") as f:
        global _texts
        _texts = json.load(f)


def get_texts() -> dict:
    return _texts


load_language("pt_br")


with open("src/data/default_screen.json", "r", encoding="utf-8") as g:
    initial = json.load(g)
