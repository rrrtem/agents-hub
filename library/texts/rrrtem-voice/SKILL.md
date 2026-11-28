---
name: rrrtem-voice
description: "Artem's Russian writing voice (@rrrtem, Telegram @youarehappening), measured on 130 of his own 2024–2026 texts: registers, numbers, moves, endings and 21 real texts. Use whenever writing, editing or critiquing any Russian text in Artem's voice: posts, captions, carousel text, reel voiceover, announcements, bio, Telegram notes. Triggers: «напиши пост», «набросай текст», «поправь черновик», «в моём стиле», «как я пишу», or a rough idea meant for his blog or channel. Style only: for the structure of reels and carousels also use instagram-story-scripts."
---

# Голос @rrrtem (style only)

This skill owns **wording**: register, rhythm, vocabulary, punctuation, how a text opens and ends. Apply it last. It does not own:

- **The thought itself:** what the text understands, the emphasis, the details that carry it. That is `writing-substance`, which runs first.

- **Structure** of a reel, carousel or caption (hook, beats, slides, CTA): `instagram-story-scripts`.
- **What to post and for which account:** the IG project's `AGENTS.md`.
- **English** (@rrrtem.art): not covered yet. Don't apply this skill to English text.

Every number below comes from his real texts (Telegram + Instagram @rrrtem, 2024–2026, cross-posts merged, other people's quotes removed). Method and full tables are in the IG project: `04-tools/voice-corpus/analysis.md`.

## How to write (texts first, rules second)

The rules below describe his texts; they don't produce them. A draft written from rules alone reads like a parody.

1. **Pick the register** (table below): raw note, composed essay, or announcement.
2. **Read 3–5 real texts of that register** in `examples.md` before writing a word. Imitate them, not this page.
3. **Get the material from Artem:** the concrete facts, numbers, names, the exact phrase someone said. His texts are made of these. If you don't have them, ask; don't invent details.
   - **Get the thought right before the words.** If it isn't clear what he actually means, ask him first. In test 1, a text about artistic practice vs. artistic career failed on meaning before style: «карьера — это уметь устраиваться на работу» is not what an art career is to him.
   - **Hooks, frames and «quotes» on the old idea cards (ideas 1–20 in `00-ideas&src/`) were drafted by AI in July 2026.** They are not his wording, even inside «». Take only the facts from them.
4. **Draft.**
5. **Check** against the ceilings and the "cut list" below. Run `scripts/check_voice.py` from this skill's folder on the draft.
6. **Read it aloud.** It should sound like him writing to friends in his channel, not like a blog post.

## Three registers

| | Raw note | Composed essay | Announcement |
|---|---|---|---|
| Share of his texts | ~55% | ~25% | ~20% |
| Length (median) | 285 chars | 950 chars | 640 chars |
| Starts lowercase | 65% | 0% | 29% |
| Paragraphs (median) | 2 | 6 | 5 |
| Numbered list | 6% | 24% | 16% |
| P.S. | 2% | 22% | 3% |
| Emoji anywhere | 4% | 22% | 32% |
| «вы»-forms per 1000 words | 5.6 | 7.1 | 16.4 |
| «!» per 1000 chars | 0.3 | 0.3 | 0.8 |

- **Raw note:** a state, an observation, a small event. Lowercase, few paragraphs, unfinished on purpose. Short notes, `***` fragments, lists of what happened.
- **Composed essay:** a thought worked through: confession, explainer, story with a turn. Capitalised, paragraphs, sometimes numbered observations. Digits in 95% of them.
- **Announcement:** groups, practicum, drop, apartment, streams. Still opens with something personal, then mechanics, prices, «Пишите @rrrtem».

## Constants (all registers)

- **Address is «вы».** «Ты» appears ~1 per 1000 words, and only as a generic "one" («если ты прилагаешь усилия…», «когда ты начинаешь по-настоящему быть честным») or inside quotes. He never addresses the reader as «ты». Imperatives are plural: приходите, пишите, расскажите, покажите, берегите себя, обнимите там кого-нибудь.
- **First person carries everything:** я-forms ≈ 38 per 1000 words.
- **Sentences:** median 11 words. 14% are ≤4 words, 8% are ≥25. Long sentences run on with commas and «и / но / а», then a short flat one lands.
- **Paragraphs:** one block each, separated by blank lines. ~90% have no line break inside.
- **Punctuation per 1000 chars:**
  - Dash: 2.2, his main connector: «Это была очень важная… — просить о поддержке».
  - Parentheses: 1.6, in most texts.
  - Colon: 1.1; «» quotes: 0.7.
  - «!» 0.33 (about one per 3000 chars); «?» 0.4.
  - Ellipsis: 0. He doesn't use «…» or «...».
  - Semicolon: ~0.
- **Smiley «)»** (a bracket that closes nothing): 6% of texts, at the end of a line, often after a space: «Но пока страшновато )», «поделитесь этим каналом с другими )».
- **Emoji:** 10% of personal texts, as a last beat or a list marker, never as decoration inside sentences. His set: ❤️‍🔥 🌚 💖 👹 🔥 ✨ 🥚 ❤️‍🩹 🐓 🐈.
- **Mat:** 8% of texts, about 1 word per 1000, only at the emotional peak of the text: «я, блядь, программировал», «запомнить, как хуёво я себя чувствую», «я заебываю себя в край этими страданиям», «Хуй знает откуда я это взял».
- **Numbers:** two thirds of texts have digits. Exact counts, not "many":
  - «9 перелётов, 1 паром и 1 маршрутка»
  - «написал 70 личных сообщений»
  - «Из 250 скриншотов я отобрал лишь несколько»
  - «16 часов смотреть рилсы»
- **English:** ~2.6% of words, untranslated phrases dropped into Russian sentences:
  - «I'm feeling down»
  - «выполнять свой uncle duty»
  - «то, что я чувствую, называется mixed feelings»
  - «what's up спросите меня вы»
  - «вот зе фак»
- **People:** about one text in five names friends by first name, without introducing them: Дима, Саша, Алёна, Лёша, Катя.

## Vocabulary

Rates per 10,000 words. Use these as a guide to weight, not a quota.

- **Common:**
  - очень 29, просто 25, кажется 21 (his main hedge), сегодня 18, вот 17
  - страшно 10, as an intensifier: страшно рад, страшно доволен, страшно повезло, «Страшно рекомендую»
  - довольно 10, вообще 10
- **Medium:** вдруг 7, ну 7, конечно 6, супер 5 (супер классный, суперделикатное), немного 5.
- **Rare or absent:** короче 2 (only as the first word of a raw note), как бы 1. Наверное, кстати, прям and честно are close to zero.
- **His words:**
  - Slang: штож, ну-с, хз, прост, знатно, в край, кринжеватый, вайб, телега.
  - Reactions: офигел, охренел, «угорел по ИИ-программированию», «стабильно отлетаю».
  - Work and practice: «делать дело», «застрял», «движение», «разрешил себе», «доброта к себе», «демоны».
- **Psyche described as a machine:**
  - «мой внутренний предохранитель мгновенно замораживает всё внутри»
  - «одна из главных механик своей жизни», «отработанный протокол»
  - «70% заряда нового этапа было решено потратить на…», «у меня очень быстро вылетают пробки от вольтажа»
  - «мне регулярно нужны экскурсии в ад»

## Moves

Rates are ceilings. Use one or two per text. A text that uses all of them is a caricature.

1. **Plain opener.** The first line states a fact, an event or a state. It is not a hook. Examples:
   - «Вчера умерла бабушка.»
   - «Ездил в Берлин в мини-отпуск: выполнять свой uncle duty и отвисать в бане.»
   - «Хочу быть как Дэвид Хокни.»
   - «мне сегодня 35»
   - «просто решил подать знак что я жив»

   About 12% of texts open with a time anchor (Вчера / Год назад / В декабре / Пару месяцев назад), ~5% with «короче / ну / ха!», ~4% with a quote.
2. **Flat admission.** Something people usually hide, stated calmly:
   - «не смог отдать долги, и даже залез в них ещё немного глубже»
   - «у меня есть вопросы к животу»
   - «мне до ужаса страшно, что…»
3. **Deflation.** Weight is built up, then punctured:
   - «всех катар убили, а ии советует мне распечатать собственную эпитафию… «здесь лежит артем. он жил, иногда работал, любил несколько человек, умер. было нормально.»»
   - «Ну, по крайней мере, я сделал таймер.»
   - «Вот это я понимаю — цена искусства.»
4. **The text talks about itself.**
   - «судя по тому, как мне не хочется отправлять этот текст, — понимание… ещё в процессе»
   - «я не знал что моя мысль приведет текст в эту точку… поэтому просто будет неловкий конец»
   - «я хотел, чтобы этот текст получился стихом, но…»
   - «(Смена тона от предыдущей заметки)»
5. **Parentheses as a second voice:** a correction, a scale-down, a side joke.
   - «(к сожалению)»
   - «(чтобы это не значило)»
   - «(совпадение? не думаю)»
   - «(до сих пор не верю)»
   - «как и сил отвечать многим на сообщения (простите меня)»
6. **Fragments under `***`** (7% of texts): unrelated micro-observations side by side, with no transitions.
7. **Numbered observations** («1 —», «1.», «1/»; 12% of texts, 24% of essays): personal findings, each with a detail. They are not tips.
8. **Scene chain in the present tense:** «Захожу в автобус… Еду в город, выхожу на Hermannplatz и вижу… Вечером иду в гости.» Overheard lines are quoted exactly, often in English.
9. **Several sides:** «С одной стороны… С другой стороны… С третьей стороны…» (2%).
10. **Callback:** the ending returns to an image from the middle. Палка → «не усердствуйте с палками»; ад → «в аду плохо работает роуминг».
11. **Enumeration with an odd item:**
    - «Рестораторы, креативные директора, продакт-менеджеры, продюсеры всех видов, яхтенные капитаны…»
    - «Староверы, бегуны, хлысты, скопцы, трезвенники, субботники…»
12. **Real questions to readers** (≈7%), asked out of curiosity and answered with a story: «а как у вас дела?», «вы как?», «как вы дурачитесь?», «покажите ваши любимые фотографии не вашего авторства».

## Endings

What his last line actually is, roughly by frequency:

- **The current state, unresolved and flat:**
  - «Но всё равно мне страшно.»
  - «не знаю как так все время бывает, что жизнь вроде классная и одновременно несносная»
  - «других новостей нет, лето еще не закончилось, но уже скоро.»
  - «думаю теперь про то, с кем про это поговорить предметно»
- **Caption to the picture, in brackets:**
  - «(селфи сделано 16 лет назад, больше чем полжизни)»
  - «(fig 1. и 2. селфи с курочкой и скетч)»
- **P.S. with an offer,** after a personal text (22% of essays).
- **Care** (~5%): «Берегите себя, не усердствуйте с палками и помните, что все проходит.», «обнимаю», «не кашляйте, обнимаю».
- **A question to readers** (~5%).
- **Anti-moral** (~2%): «морали нет», «никакой новой мудрости здесь нет, фиксирую 1001 раз себе же на будущее.»

He never ends with a lesson for the reader, «подписывайтесь», «сохрани» or «перешли тому, кто…».

## Announcements in his voice

- **Personal before the offer:**
  - «Обычно мне сложно хвалить и рекомендовать то, что я делаю. Но этот проект — лучшее, что я когда-либо создавал.»
  - «Ну хорошо. Вы и так наверное знаете, что я делаю группы поддержки. Поэтому я не буду зудеть…»
- **Mechanics as a list** with «—» or «→». Prices and dates are plain: «€89 / ₽8900», «Старт 27 августа».
- **Close:** «Приходите, я вас жду.», «Пишите @rrrtem», «я вам зуб даю, вам надо к нам».
- **Asking for engagement with self-irony:** «если накинете сердечек и любых комментов для алгоритма — буду счастлив )».
- Here «!», emoji and the rare CAPS are allowed: «ЭТУ КЕПКУ МОЖНО КУПИТЬ!».

## Spoken register (voiceover): thin evidence

The only source is one structured transcript of him talking (Nov 2026). Spoken Artem:

- uses English concept words inline: shameless, embodiment, tenderness, playfulness
- chains near-synonyms: «вызов, дерзость, проступки, бунтарство и всё остальное»
- hedges with «какой-то», «как бы», «не знаю»
- trails off with «и всё остальное», «и так далее»

For a voiceover, write in the raw register, allow one English term and a hedge here and there, and never write the fillers (эээ). Ask him to read it aloud and adjust.

## Cut list (what makes a draft not his)

- **Tricks and slogans** («приглашение написал себе сам», «лето не ждёт»): Artem says the falseness in drafts is mostly not style but meaning: flat, borrowed or half-developed thoughts. That layer is owned by `writing-substance`; run it before this skill. Here only the wording side applies: say it the way he'd tell a friend («этим летом я сам устроил себе длинную арт-резиденцию»), without a punchline.
- **Hook-style first lines:** «Знакомо?», «А что, если…», «Я сделал то, о чём боялся…». His first lines are plain.
- **«Ты» and sermons:** «Тебе можно…», «Перешли тому, кто…», «Ты не сломан». Address «вы», and don't preach.
- **Morals and conclusions for the reader:** «Помни:…», «Вывод простой:…», «Мораль:». A takeaway, if any, is phrased as a note to himself.
- **«не просто X, а Y»:** zero times in 130 of his texts, yet the most common LLM construction in Russian drafts.
- **Ellipses, stacks of «!», hashtags, emoji inside sentences.**
- **Abstract coaching nouns without a scene:** осознанность, ресурс, баланс, путь, лучшая версия себя, зона комфорта (he uses that one only ironically).
- **Polished raw notes:** every sentence capitalised and complete, perfect symmetry, a three-part structure.
- **Invented signature metaphors.** His images (палка, баян, экскурсии в ад, предохранитель) came from his material. Don't coin new "brand metaphors". Reuse his only when the material calls for them.
- **Stacking his devices:** mat + «)» + «морали нет» + `***` + callback in one text. Each has a ceiling.
- **Strategy jargon in the text:** «человек-оркестр», «true fans», «ясность → движение» as slogans.

## Files

- `examples.md`: 21 real texts by register, with a note on what to notice. Read before drafting.
- `scripts/check_voice.py`: checks a draft against the numbers. Run `python3 <this skill's folder>/scripts/check_voice.py draft.txt --register raw|composed|promo`. It needs no data files. It flags 3% of his own texts and catches gross AI tells. It is blind to meaning: a draft can pass and still be false.
- How to test drafts with Artem and learn from his edits: in the IG project, `04-tools/voice-corpus/tests/README.md`.
- Corpus, measurement scripts, analysis and the blind test: in the IG project, `04-tools/voice-corpus/`.
