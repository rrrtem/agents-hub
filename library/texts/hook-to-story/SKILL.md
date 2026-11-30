---
name: hook-to-story
description: "Use when a raw idea, note, transcript or hook has to become a strong post or story, especially on an Instagram Studio card: finding which ideas are there, searching for a hook, analysing an idea, making the next version of Ideas, Structure or Words, or finding out why a story is flat and where it broke. Triggers: «какие у меня идеи», «разверни идею», «найди хук», «сделай анализ идеи», «слабые места», «как сделать историю интересной», «структура поста», «новая версия», «следующая версия черновика», «проверь метод», card numbers with a rough thought next to them."
---

# Hook to story

The method Artem uses to develop a post. It exists so that Artem doesn't get lost in thoughts: it keeps what is understood apart from what is still open, and shows on which level the work is.

**This skill owns the order of work.** Three skills do the work inside it, in this order: `writing-substance` (is the thought true and Artem's?), `instagram-story-scripts` (hooks and slides), `rrrtem-voice` (Russian wording; English has no voice guide, so ask for examples).

## The path

Inputs → Ideas → Structure → Words → Text. Going back up is normal.

| Level | Question | What it is | A new version when | Move down when |
|---|---|---|---|---|
| **Inputs** | What did Artem say? | Original words, verbatim | never: only add | – |
| **Ideas** | What do we want to say? | First line: the hook, which is also the main idea. Then a flat list, one idea per line | the main idea or the hook changed | the first line catches and says the main thing |
| **Structure** | What is each slide about, in order? | One line per slide | slides or their order changed | every slide adds something new |
| **Words** | How do we say it? | Wording inside one structure, options per slide | a new round of wording | nothing invented, no line kept only for its sound |
| **Text** | What goes out? | One text, assembled by Artem | never: it has no versions | Artem decides |

Research and Posts stand beside the path and feed any level.

**Open questions don't block the way down.** A slide with a `[question?]` shows exactly where the story is missing.

## One round

1. **Read** the card, its sources and the newest version of the level. If an entry `replaces` that version, its text is the version now.
2. **Save Artem's new words first,** verbatim, as an input.
3. **Search the archive** for the topic in several phrasings. Link the posts that matter. Put quotes with their date and place into a research entry. A therapy quote is marked private and never enters a version without Artem's yes.
4. **Write the next version** from the newest one, with one sentence on what changed. It is simply the next version, with nothing to accept.
5. **Write its analysis** (Ideas) as a separate part.
6. **Ask for one thing:** the answer that would change the most, as one concrete moment.

## Ideas

The version holds **only what is understood**:

- **Line 1 is the hook and the main idea at once.** A main idea that doesn't catch is a topic. A hook that doesn't carry the main idea is a trick.
- **The rest is a flat list,** one idea per line, in Artem's words. Keep hedges («планирую», «может быть»): a plan is not a deed.
- Additions of yours stand in ⟨⟩. A line from a source ends with `[§ name](link)`.

Headings, labels, numbering, questions and criticism belong to the analysis.

### Hook search

It happens here, because the hook decides the structure: «5 приёмов» promises five slides, «не помирать» promises an explanation.

Offer 3 or 4 candidates. Give each one line on what it opens and one on its problem. Then name your pick.

1. Start from the **reader's** pain or promise. A line about Artem usually loses to a line about the reader.
2. Prefer Artem's own phrase, however rough. Clean the typos and keep the words.
3. Keep it short for a cover (about 7 words). The rest goes to a second line.
4. The strongest detail is often a bad hook: it catches without saying the main idea. Keep it for a slide.

> Idea: приёмы, как ходить в Лувр.
> Agent's pick: ⟨Я хожу в Лувр играть.⟩ It says the idea, but it is about the author.
> Artem's: «Как ходить в Лувр (или другой большой музей) и не помирать — 5 приёмов». A pain the reader knows, a promise, a number, and slang that only Artem would use.

### Analysis

Four sections, in this order. Every weak place comes with its cure.

| Section | What goes in |
|---|---|
| **Хук** | The candidates, the one in use first |
| **Сильные направления** | What already pulls, and where it could lead |
| **Слабые места** | The problem, then «Сильнее: …» |
| **Вопросы** | Up to 3, each answerable with one concrete moment |

Tests for weak places:

- Could anyone have posted it?
- Is it lived, or only planned?
- Where is the turn? If everything works out, find what failed or what was walked past.
- What does the reader need that they don't have (a city, a card, a friend)?
- Whose rule is it? A borrowed method needs the place where Artem departs from it.
- Which scene is missing? Without a scene, advice has nothing to save the reader from.
- Is the strangest true detail in?

What you agree on moves up into the next version. The analysis is rewritten for it.

## Structure

- **Slide 1 is always the cover, and the cover is the hook.**
- **Slide 2 is always the landing and some explanation,** built on one scene. The reader already believes the general claim.
- Then the rhythm the hook promised. A list: приём 1, 2, 3, 4, 5. A story: beats that each change the terms.
- For a list, go from what anyone can do to the most personal. Say that the order is yours.
- One line per slide. A gap is a `[question?]` on its slide.

## Words

Work inside one structure. Give options for a slide as separate quotes, so that a piece can be taken alone. Check every sentence against the sources (`writing-substance`, `check_source.py`), then the voice.

## When something feels off

| Symptom | Go to |
|---|---|
| False, flat, anyone could have written it | Ideas |
| It sags, repeats, the order is wrong | Structure |
| Right thought, wrong sound | Words |
| A fact, scene or image is missing | Inputs, Research |

## In Studio

Use the terminal commands from the IG project's `AGENTS.md`. The tags for each level are in the Studio repo's README, under “Levels of a card”.

| What | `append_entry` |
|---|---|
| Ideas | `notes`, `title` = a short name, `metadata {"level":"ideas","version":N,"why":"…"}` |
| Analysis | `notes`, `metadata {"level":"ideas","version":N,"part":"analysis"}`, body with `## Хук` etc.; points separated by a blank line, the second line of a point is its note |
| Structure | `ai_draft`, `metadata {"level":"structure","ideas":N,"why":"…"}`, body `## Слайд 1 · Обложка` and a line |
| Words | `ai_draft`, `metadata {"level":"words","structure":N,"full":true,"why":"…"}`, body `## Slide 1` and the text, every slide. The last Words are the text of the post |
| Artem's words from a chat | `create_source` (`note`, author Artem) and `link_source` |
| Archive finds | `link_source` for each post, plus a `research` entry |

`why` says what changed, for example «Хук теперь твой, и вместе с ним появилась боль». Before version 1, read what the card already has: hooks and “quotes” on the July 2026 cards (ideas 1–20) are AI text. Take facts from them, and never the thought or the wording.

## Mistakes seen in practice

| Mistake | What to do |
|---|---|
| Labelled fields or numbered parts inside Ideas | A hook line and a flat list |
| Questions mixed into the version | Put them in the analysis |
| A suggestion that waits for Keep or Drop | Save it as the next version |
| The agent's neat sentence shown as Artem's | ⟨⟩, or a question |
| Slides drafted from a list of methods with no scene | Ask for one moment per method |
| A general claim on slide 2 | One scene |
| A separate clean text | The last Words are the text |
