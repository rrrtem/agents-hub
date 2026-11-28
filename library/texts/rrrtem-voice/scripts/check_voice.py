"""Check a Russian draft against the numbers measured on Artem's own texts (2024–2026).
Not a quality score: it only catches what his texts almost never do.
Calibrated on his own 161 texts (2024–2026).

Usage: python3 check_voice.py draft.txt [--register raw|composed|promo]
       cat draft.txt | python3 check_voice.py - --register raw
Exit code 1 when there are flags.
"""
import re, sys, statistics as st

args = [a for a in sys.argv[1:] if not a.startswith("--")]
reg = "raw"
if "--register" in sys.argv:
    reg = sys.argv[sys.argv.index("--register") + 1]
    args = [a for a in args if a != reg]
text = sys.stdin.read() if not args or args[0] == "-" else open(args[0], encoding="utf-8").read()
t = text.strip()
N = max(1, len(t))
words = re.findall(r"[A-Za-zА-Яа-яЁё][\wЁё'-]*", t)
lw = [w.lower() for w in words]
W = max(1, len(lw))
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-✙✛-❩❶-➿❤✨]")  # ✚ (U+271A) is his list bullet
flags, notes = [], []


def per1k(pat):
    return 1000 * len(re.findall(pat, t)) / N


# --- things his texts almost never do
if re.search(r"(?<![,\s])\s?(…|\.\.\.)", t) and not re.search(r",\s?(…|\.\.\.)", t):
    flags.append("trailing ellipsis («…» / «...»): he never trails off with dots (his only «…» are list tails like «танцы, …»)")
ex_rate = 6.0 if reg == "promo" else 2.0
if t.count("!") >= 3 and per1k("!") > ex_rate:
    flags.append(f"too many «!»: {t.count('!')} in {len(t)} chars (his ≈ {0.8 if reg == 'promo' else 0.3} per 1000 chars)")
if re.search(r"(^|\s)#[A-Za-zА-Яа-яЁё]", t) and not t.lstrip().startswith("#daily"):
    flags.append("hashtags: he almost never uses them")

# «ты» addressing the reader (generic «если ты…/когда ты…» and quotes are fine)
unquoted = re.sub(r"«[^»]*»|\"[^\"]*\"", " ", t)
ty = list(re.finditer(r"\b(ты|тебе|тебя|тобой|твой|твоя|твоё|твое|твои)\b", unquoted, re.I))
ty_direct = [m for m in ty if not re.search(r"(если|когда|пока|чем|как будто|хранишь ли|что)\s+$",
                                             unquoted[max(0, m.start() - 15):m.start()], re.I)]
imp2 = re.findall(r"\b(перешли|сохрани|подпишись|листай|отметь)\b", unquoted, re.I)
if len(ty_direct) >= 3 or imp2:
    flags.append(f"«ты»-address ({len(ty_direct)} forms, SMM imperatives: {', '.join(imp2) or '—'}): he writes to readers as «вы»")

BANNED = [
    (r"\bзнакомо\?", "«Знакомо?» hook (0 in his texts)"), (r"а что,? если", "«А что, если…» hook (0 in his texts)"),
    (r"\bпомни(те)?:", "sermon «Помни:»"), (r"\bвывод простой", "moral «Вывод простой»"), (r"\bмораль:", "explicit «Мораль:»"),
    (r"\bне просто [а-яё]+, а\b", "«не просто X, а Y» (0 in his texts)"),
    (r"в этом посте", "SMM skeleton «в этом посте»"), (r"\bлистай(те)?\b", "SMM «листай»"),
    (r"\bсохрани(те)?,? чтобы", "SMM «сохрани, чтобы…»"), (r"подпиш(ись|итесь)", "«подпишись»"),
    (r"(^|\n)\s*друзья,", "«Друзья,» opener"), (r"ты не сломан", "sermon «ты не сломан»"),
    (r"\bвселенная (подсказ|говор)", "esoteric cliché"),
]
for pat, name in BANNED:
    if re.search(pat, t, re.I):
        flags.append(name)
COACH = [r"лучш(ая|ей|ую) верси(я|и|ю) себя", r"\bосознанност", r"\bресурс(е|а|ом|ы)?\b", r"выйти из зоны комфорта",
         r"\bбаланс", r"\bпуть к себе", r"\bпроработ", r"\bтрансформац", r"\bнаполненност"]
coach = [c for c in COACH if re.search(c, t, re.I)]
if len(coach) >= 2:
    flags.append(f"{len(coach)} coaching nouns: he uses such a word once in a rare text, never in clusters")

# his signature devices stacked into one text
dev = {
    "mat": bool(re.search(r"(ху[йёея]|пизд|бля[тд]|заеб|заёб|охуе|проёб|хуяр)", t, re.I)),
    "smiley )": False,
    "«морали нет»": bool(re.search(r"морали (у этой истории )?нет", t, re.I)),
    "***": bool(re.search(r"^\s*\*\*\*\s*$", t, re.M)),
    "care sign-off": bool(re.search(r"(обнимаю|берегите себя|не кашляйте)", t, re.I)),
    "emoji": bool(EMOJI.search(t)),
}
depth = 0
for ch in t:
    if ch == "(":
        depth += 1
    elif ch == ")":
        if depth:
            depth -= 1
        else:
            dev["smiley )"] = True
used = [k for k, v in dev.items() if v]
if len(used) >= 4:
    flags.append(f"stacked signature devices ({', '.join(used)}): each appears in ≤10% of his texts")
n_emo = len(EMOJI.findall(t))
if reg != "promo" and n_emo > 4:
    flags.append(f"{n_emo} emoji outside an announcement: he uses 0–1, as a last beat")

# --- numbers (soft)
sents = [s for s in re.split(r"(?<=[.!?])\s+|\n+", t) if re.search(r"[А-Яа-яЁё]", s)]
if sents:
    sw = [len(re.findall(r"[\wЁё-]+", s)) for s in sents]
    notes.append(f"sentence median {st.median(sw):.0f} words (his 11); ≤4 words {100*sum(x <= 4 for x in sw)/len(sw):.0f}% (his 14%)")
    dotted = [x for s, x in zip(sents, sw) if s.rstrip().endswith((".", "!"))]
    if reg != "promo" and len(dotted) >= 6 and st.median(dotted) < 7:
        flags.append(f"choppy full-stop sentences (median {st.median(dotted):.0f} words, his 11): punchy-copywriter rhythm")
first = t[:1]
if reg == "raw" and first.isupper():
    notes.append("raw note starts with a capital: 65% of his raw notes start lowercase (fine if deliberate)")
if reg == "composed" and first.islower():
    flags.append("composed essay starts lowercase: 0% of his essays do")
if reg != "raw" and not re.search(r"\d", t):
    notes.append("no digits: 95% of his essays and 81% of announcements contain concrete numbers")
ya = 1000 * sum(lw.count(x) for x in ["я", "мне", "меня", "мной", "мой", "моя", "моё", "мое", "мои"]) / W
notes.append(f"я-forms {ya:.0f} per 1000 words (his ≈ 38; announcements ≈ 24)")
notes.append(f"dash {per1k('—'):.1f} per 1000 chars (his 2.2) · parentheses {per1k(re.escape('(')):.1f} (his 1.6)")

print(f"register: {reg} · {len(t)} chars · {len(sents)} sentences")
print("\nFLAGS (things his texts almost never do):" if flags else "\nFLAGS: none")
for f in flags:
    print("  ✗", f)
print("\nNUMBERS:")
for n in notes:
    print("  ·", n)
sys.exit(1 if flags else 0)
