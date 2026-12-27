"""Build the plugin's reference files from knowledge/. Run after changing any lesson note.

Turns timestamps into links, writes the lesson index, and refuses to ship transcripts.
Before a release, raise "version" in plugin.json. Installed copies only update when it changes.
"""
import re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "knowledge", ROOT / "plugins/startup-mentor/skills/mentor/references"


def seconds(t):
    n = 0
    for part in t.split(":"): n = n * 60 + int(part)
    return n


def link(text, vid):
    return re.sub(r"\[(\d[\d:]*)\](?!\()", lambda m: f"[{m[1]}](https://youtu.be/{vid}?t={seconds(m[1])})", text)


def field(fm, key):
    value = re.search(rf"^{key}: *(.*)$", fm, re.M)[1].strip()
    quoted = len(value) > 1 and value[0] == value[-1] and value[0] in "'\""
    return value[1:-1] if quoted else value


lessons = OUT / "lessons"
shutil.rmtree(lessons, ignore_errors=True)
lessons.mkdir(parents=True)
index, topics, vids, who = [], {}, {}, {}
for path in sorted((SRC / "lessons").glob("*.md")):
    _, fm, body = path.read_text(encoding="utf-8").split("---\n", 2)
    n, title, speaker = path.stem, field(fm, "title"), field(fm, "speaker")
    vid = re.search(r"v=([\w-]+)", field(fm, "url"))
    vids[n] = vid[1] if vid else None
    era, voice = field(fm, "era"), field(fm, "voice")
    tags = [t.strip() for t in field(fm, "topics").strip("[]").split(",")]
    for t in tags: topics.setdefault(t, []).append(n)
    answers = re.findall(r"^  - (.+)$", fm, re.M)
    limits = re.search(r"## Limits and exceptions\n.*?(?=\n## |\Z)", body, re.S)[0]
    body = body.replace(limits, "").replace("## Teachings", limits.strip().replace("## Limits and exceptions", "## Limits and exceptions\nWritten by the note taker. Credit a line to the speaker only where it says he or she said it.") + "\n\n## Teachings", 1)
    who[n] = speaker.split(", interviewed")[0]
    header = f"# {title}\n\n{speaker} | {voice} | year: {era} | {field(fm, 'url')}\n"
    (lessons / path.name).write_text(header + (link(body, vids[n]) if vids[n] else body), encoding="utf-8")
    index.append(f"**{n} {title}** ({speaker}; {voice}{'' if era == 'not stated' else ', ' + era})\n" + " ".join(answers))

(OUT / "index.md").write_text(
    "# Lesson index\n\nEach entry lists questions that lesson answers. Open `lessons/NN.md` for the substance.\n\n## By topic\n\n"
    + "\n".join(f"- {t}: {', '.join(ns)}" for t, ns in sorted(topics.items()))
    + "\n\n## Lessons\n\n" + "\n\n".join(index) + "\n", encoding="utf-8")

# Each disagreement goes into every lesson it involves, with speakers named, so reading one lesson shows who differs.
differs = {}
for line in re.findall(r"^- \*\*.+$", (SRC / "tensions.md").read_text(encoding="utf-8"), re.M):
    out, current, named = [], None, set()
    for piece in re.split(r"(\b\d{2}(?= \[)|\[\d[\d:]*\])", line):
        if re.fullmatch(r"\d{2}", piece):
            current = piece
            named.add(piece)
            piece = f"{who[piece]} ({piece})"
        elif re.fullmatch(r"\[\d[\d:]*\]", piece):
            if piece not in (SRC / f"lessons/{current}.md").read_text(encoding="utf-8"):
                sys.exit(f"STOP: tensions.md cites {current} {piece}, which isn't in that lesson's note")
            piece = link(piece, vids[current])
        out.append(piece)
    for n in named: differs.setdefault(n, []).append("".join(out))
for n, lines in differs.items():
    with open(lessons / f"{n}.md", "a", encoding="utf-8") as f:
        f.write("\n\n## Where speakers differ\n" + "\n".join(lines) + "\n")
(OUT / "tensions.md").unlink(missing_ok=True)
shutil.copy(ROOT / "LICENSE", ROOT / "plugins/startup-mentor/LICENSE")

for f in (ROOT / "private-transcripts").glob("*.txt"):
    probe = f.read_text(encoding="utf-8")[2000:2200]
    for shipped in (ROOT / "plugins").rglob("*"):
        if shipped.is_file() and probe in shipped.read_text(encoding="utf-8", errors="ignore"):
            sys.exit(f"STOP: transcript text from {f.name} found in {shipped}")
size = len((OUT / "index.md").read_text())
print(f"{len(index)} lessons built, index about {size // 4} tokens")
