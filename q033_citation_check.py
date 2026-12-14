# Q33: check that every citation points to a real source
# that actually supports the sentence.
# Runs with plain Python.
import re

SOURCES = {
    1: "The Gold card has a $95 annual fee.",
    2: "Gold card purchases abroad have no foreign "
       "transaction fee.",
}

answer = ("The Gold card costs $95 per year [1]. "
          "It has no foreign transaction fee [2]. "
          "It also includes free lounge access [2]. "
          "Cash advances are free [3].")

def words(text):
    return set(re.findall(r"[a-z0-9$%]+", text.lower()))

def check(answer, sources, min_overlap=0.3):
    report = []
    for sentence in re.split(r"(?<=\.)\s+", answer):
        ids = [int(n) for n in re.findall(r"\[(\d+)\]",
                                          sentence)]
        claim = re.sub(r"\[\d+\]", "", sentence)
        if not ids:
            report.append(("NO CITATION", sentence))
            continue
        for i in ids:
            if i not in sources:
                report.append(("UNKNOWN SOURCE", sentence))
                continue
            overlap = (len(words(claim) & words(sources[i]))
                       / len(words(claim)))
            status = ("OK" if overlap >= min_overlap
                      else "WEAK SUPPORT")
            report.append((status, sentence))
    return report

for status, sentence in check(answer, SOURCES):
    print(f"{status:15} {sentence}")
