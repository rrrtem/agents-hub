"""Truth-to-source check: which sentences of a draft have little support in the author's own material?

Russian-aware but crude: compares word stems (first 5 letters of content words) and stem pairs.
A low score doesn't prove an invention. It means "the source doesn't say this; check it".
- Unmarked sentence with low support → either mark it ⟨⟩ (your own thought) or cut it / turn it into a [question].
- ⟨…⟩ segments and […] blanks are reported separately (they are declared additions and gaps).

Usage:
  python3 check_source.py draft.md source.txt [more sources …] [--posts 950,1078] [--threshold 0.5]
  --posts   also use these Telegram posts of Artem (ids from t.me/youarehappening/<id>), from the voice corpus
            (in the IG project: 04-tools/voice-corpus/data/tg.jsonl). The corpus is found, in this order, via:
            1) the env var RRRTEM_VOICE_CORPUS (path to the voice-corpus folder);
            2) the first folder above the current directory that has 04-tools/voice-corpus;
            3) the same search upward from this script's own folder.
            The script works from any location: hub library, repo copy or project.

Use SPECIFIC sources: the transcript and the few posts the draft draws on. The whole corpus makes almost
any sentence look supported. Calibration (2026-11-28, test 2, threshold 0.5): sentences taken from his
material: 3/39 flagged · the AI's own additions: 3/8 · an old draft written from an AI summary: 7/8.
"""
import json, re, sys
from pathlib import Path

args = sys.argv[1:]
posts = []
if "--posts" in args:
    posts = [int(x) for x in args[args.index("--posts") + 1].split(",") if x.strip()]
thr = 0.5
if "--threshold" in args:
    thr = float(args[args.index("--threshold") + 1])
files = [a for a in args if not a.startswith("--") and not re.fullmatch(r"[0-9.,]+", a)]
if len(files) < 2 and not (files and posts):
    sys.exit(__doc__)
draft_path, sources = Path(files[0]), [Path(p) for p in files[1:]]

STOP = set("""это этот эта эти того тому том чтобы когда тогда потом теперь сейчас только очень просто может какой какая какие
который которая которые потому поэтому почему всегда снова между через после перед около чтото какойто както кажется
вообще тоже также даже ещё еще себя себе свой своя свои своих меня мной мне него нему ними
есть было были быть будет будут можно нужно надо""".split())


def stems(text):
    words = re.findall(r"[а-яёa-z]{4,}", text.lower().replace("ё", "е").replace("-", ""))
    return [w[:5] for w in words if w not in STOP]


def find_corpus():
    """The voice-corpus folder: env var, then upward from cwd, then upward from this script."""
    import os
    env = os.environ.get("RRRTEM_VOICE_CORPUS")
    if env:
        p = Path(env).expanduser()
        if (p / "data" / "tg.jsonl").is_file():
            return p
        sys.exit(f"RRRTEM_VOICE_CORPUS={env} has no data/tg.jsonl")
    for start in (Path.cwd(), Path(__file__).resolve().parent):
        for d in (start, *start.parents):
            p = d / "04-tools" / "voice-corpus"
            if (p / "data" / "tg.jsonl").is_file():
                return p
    sys.exit("Voice corpus not found. Run from inside the IG project (it has 04-tools/voice-corpus/), "
             "or set RRRTEM_VOICE_CORPUS to the path of the voice-corpus folder.")


src_text = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in sources)
if posts:
    data = find_corpus() / "data"
    for line in (data / "tg.jsonl").open(encoding="utf-8"):
        r = json.loads(line)
        if r["id"] in posts:
            src_text += "\n" + r["text"]
src_stems = stems(src_text)
src_set = set(src_stems)
src_pairs = set(zip(src_stems, src_stems[1:]))

draft = draft_path.read_text(encoding="utf-8")
draft = re.sub(r"```[a-z]*", "", draft)
marked = re.findall(r"⟨([^⟩]*)⟩", draft)
blanks = re.findall(r"\[([^\]]*)\]", draft)
plain = re.sub(r"⟨[^⟩]*⟩", " ", draft)
plain = re.sub(r"\[[^\]]*\]", " ", plain)
plain = re.sub(r"^#.*$", " ", plain, flags=re.M)

sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", plain) if len(stems(s)) >= 3]


def support(s):
    st = stems(s)
    uni = sum(1 for w in st if w in src_set) / len(st)
    pairs = list(zip(st, st[1:]))
    bi = sum(1 for p in pairs if p in src_pairs) / len(pairs) if pairs else uni
    return round(0.6 * uni + 0.4 * bi, 2)


scored = sorted(((support(s), s) for s in sents), key=lambda x: x[0])
low = [(sc, s) for sc, s in scored if sc < thr]
print(f"draft: {draft_path.name} · sources: {', '.join(p.name for p in sources) or '—'}{' + posts ' + ','.join(map(str, posts)) if posts else ''}")
print(f"{len(sents)} unmarked sentences · {len(low)} with low support (< {thr}) · {len(marked)} ⟨marked⟩ additions · {len(blanks)} [blanks]\n")
if low:
    print("LOW SUPPORT: check each one, then mark it ⟨⟩, ask a [question] or cut it")
    for sc, s in low:
        print(f"  {sc:.2f}  {s[:140]}")
print("\nMARKED ADDITIONS (yours, by declaration):")
for m in marked:
    print(f"  {support(m) if len(stems(m)) >= 3 else '—':>4}  ⟨{m[:120]}⟩")
sys.exit(1 if low else 0)
