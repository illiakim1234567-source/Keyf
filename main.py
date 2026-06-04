import keyboard
import pyperclip
import time

RU_TO_EN = {
    'й': 'q', 'ц': 'w', 'у': 'e', 'к': 'r', 'е': 't',
    'н': 'y', 'г': 'u', 'ш': 'i', 'щ': 'o', 'з': 'p',
    'х': '[', 'ъ': ']',
    'ф': 'a', 'ы': 's', 'в': 'd', 'а': 'f', 'п': 'g',
    'р': 'h', 'о': 'j', 'л': 'k', 'д': 'l',
    'ж': ';', 'э': "'",
    'я': 'z', 'ч': 'x', 'с': 'c', 'м': 'v',
    'и': 'b', 'т': 'n', 'ь': 'm',
    'б': ',', 'ю': '.', '.': '/'
}

RU_TO_EN.update({
    k.upper(): v.upper()
    for k, v in list(RU_TO_EN.items())
    if k.isalpha()
})

EN_TO_RU = {v: k for k, v in RU_TO_EN.items()}


def ru_to_en(text):
    return "".join(RU_TO_EN.get(c, c) for c in text)

def en_to_ru(text):
    return "".join(EN_TO_RU.get(c, c) for c in text)

def detect_layout(text):
    ru = sum(1 for c in text.lower() if 'а' <= c <= 'я' or c == 'ё')
    en = sum(1 for c in text.lower() if 'a' <= c <= 'z')
    return "ru" if ru > en else "en"

def fix_text(text):
    return ru_to_en(text) if detect_layout(text) == "ru" else en_to_ru(text)

def on_hotkey():
    old_clipboard = pyperclip.paste()

    pyperclip.copy("")
    time.sleep(0.05)

    keyboard.send("ctrl+c")
    time.sleep(0.3)

    text = pyperclip.paste()

    if not text:
        pyperclip.copy(old_clipboard)
        return

    fixed = fix_text(text)

    pyperclip.copy(fixed)
    time.sleep(0.05)
    keyboard.send("ctrl+v")
    time.sleep(0.1)

    pyperclip.copy(old_clipboard)


keyboard.add_hotkey("ctrl+u", on_hotkey, suppress=True)
keyboard.wait()