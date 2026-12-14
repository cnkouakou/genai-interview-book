# Q2: the same message costs different amounts of tokens.
# Setup:  pip install tiktoken
import tiktoken

enc = tiktoken.get_encoding("o200k_base")

texts = {
    "English": "Please reset my password before Monday.",
    # \u00e9 is an e with an acute accent
    "French": "Merci de r\u00e9initialiser mon mot de "
              "passe avant lundi.",
    "Swahili": "Tafadhali badilisha nenosiri langu "
               "kabla ya Jumatatu.",
    "JSON": '{"action": "reset_password", '
            '"deadline": "monday"}',
}

for name, text in texts.items():
    ids = enc.encode(text)
    words = len(text.split())
    print(f"{name:9} {len(text):3} chars  "
          f"{words:2} words  {len(ids):3} tokens")
    # Show how the text was split
    print("   ", [enc.decode([i]) for i in ids][:12])
