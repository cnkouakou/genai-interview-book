# Q25: answer in the language of the LATEST user message.
# Runs with plain Python. For more languages, use a
# library such as lingua or fasttext instead.
import re

FR = {"le", "la", "les", "est", "je", "vous", "mon", "ma",
      "pour", "avec", "une", "des", "carte", "merci", "quel"}
EN = {"the", "is", "my", "you", "for", "with", "a", "an",
      "card", "thanks", "what", "how", "please"}

def detect(text):
    words = re.findall(r"[a-z]+", text.lower())
    fr = sum(w in FR for w in words)
    en = sum(w in EN for w in words)
    if fr == en:
        return None          # unclear: keep last language
    return "fr" if fr > en else "en"

SYSTEM = ("Reply in the language of the user's latest "
          "message. Keep product names, amounts and codes "
          "exactly as written. Current language: {lang}.")

def next_system_prompt(history, last_lang="en"):
    lang = detect(history[-1]["content"]) or last_lang
    name = {"en": "English", "fr": "French"}[lang]
    return SYSTEM.format(lang=name), lang

history = [{"role": "user",
            "content": "What is my card limit?"},
           {"role": "user",
            "content": "Merci. Et pour la carte Gold ?"},
           {"role": "user", "content": "OK"}]

lang = "en"
for i in range(1, len(history) + 1):
    prompt, lang = next_system_prompt(history[:i], lang)
    print(f"turn {i}: {lang} | {history[i-1]['content']}")
