# Startup Mentor

A startup mentor that runs inside Claude Code. It advises you using lessons from YC's Startup School, tells you which talks its advice comes from when you ask, and can remember your startup between sessions.

It's free and uses the Claude Code access you already have. There's no separate app, account or API key.

**This is an independent project. It is not affiliated with, endorsed by or sponsored by Y Combinator.**

## Install

In a Claude Code session:

```
/plugin install startup-mentor --marketplace cadesec/startup-mentor
```

Or from your shell:

```bash
claude plugin install startup-mentor --marketplace cadesec/startup-mentor
```

You need a recent Claude Code: 2.1.275 or later for the first command, 2.1.292 or later for the second. Run `claude update` if yours is older.

The install screen warns that a hook can approve Read, Write and Edit calls. The hooks are there so the mentor can open its own lessons and your saved notes without asking you each time. They only cover the mentor's own folder and `~/.startup-mentor/`.

## Use it

Start a new session and run:

```
/startup-mentor:mentor
```

It asks what you're building and goes from there. You can also start with a question:

```
/startup-mentor:mentor Should I run ads to get my first customers?
```

After that, just talk. It stays your mentor for the rest of that conversation, and it only starts when you run the command, so your other sessions aren't affected.

**Coming back later:** run the command again, even if you reopen an old conversation. Claude Code drops the mentor's access to its lessons when a conversation is closed, and the command restores it.

## What to expect

These are shortened from test conversations. The founders are made up.

**It looks for the problem behind the question.**

> **Founder:** My roommate thinks we should add a social feed so people share budgets. Worth building?
>
> **Mentor:** My read is no, not yet. A feed is a way to grow, and you don't yet know why people stay. About 370 of your 400 signups left, and you don't know why the other 30 stayed. [...] Your Jan 5 calls are the test, so add two behavior questions: Do you already share or compare money with a roommate or friends? How? Show me the last time that happened.

**It follows up on what you said you'd do.**

> **Founder:** I didn't do the calls. Finals. But I built the social feed over the weekend and 12 people posted!
>
> **Mentor:** Finals is a real reason, and I won't press on it. But you found time over the weekend to build a feature, and the calls didn't get that time. [...] David Lieb's warning is about shallow actions: one post is a single event, and what counts is whether people come back.

**It says when the lessons don't have the answer.**

> **Founder:** How do restaurants usually buy software and what will they pay?
>
> **Mentor:** I can't tell you what restaurants typically buy or pay. The lessons I teach from don't cover restaurant software, and I'd be guessing about how your market behaves. Your first job is to find that out from real buyers.

## How it works

The knowledge base is a set of notes on 35 Startup School videos, one file per lesson. Each note covers the reasoning, examples, numbers and exceptions, with timestamps. Each note also lists where other speakers disagree, so the mentor can tell you when advice is split.

Installing the plugin puts those notes on your computer as text files. When you ask something, Claude checks a short index, then usually opens one to three lessons, which is why you'll see it reading files. It never loads the whole library at once. The thinking is done by Claude, on your own account. Nothing else runs on your computer, and nothing depends on mine.

Its wording tells you where advice comes from:

| Source | How it sounds |
|---|---|
| A lesson says it | Gives it as plain advice. Names the speaker and links the talk now and then, for a quote or idea worth hearing from them |
| Drawn from several lessons | Says it's putting ideas together, or that the advice is split |
| Its own judgment about your case | "My read" |
| Not in the lessons | Says so, and suggests who to ask |

To see the sources, ask "where does that come from?" It names the speakers and links their talks.

## Your notes and privacy

The mentor asks before saving anything. If you agree, it keeps two plain text files on your computer, in `~/.startup-mentor/`:

- `profile.md`: where your startup stands now
- `log.md`: your decisions, commitments and results, with dates

You can read, edit or delete them at any time, or ask the mentor to forget something. This project has no server and collects nothing. Your conversation, including those notes when the mentor reads them, goes through Claude like any other Claude Code session.

## Update

```bash
claude plugin update startup-mentor@startup-mentor
```

Restart Claude Code afterwards. To get updates automatically, open `/plugin`, go to **Marketplaces**, select `startup-mentor` and turn on auto-update.

## Uninstall

```bash
claude plugin uninstall startup-mentor@startup-mentor
claude plugin marketplace remove startup-mentor
```

Your saved notes stay in `~/.startup-mentor/`. Delete that folder if you don't want them.

## Known limitations

- It can misstate a lesson, usually by leaving out a condition the speaker attached. In testing of the first version, a strict grader found at least one fault in 21 of 56 answers. None were rated harmful, but ask for the source and check the talk before you act on something that matters.
- Links open the whole talk, not the exact moment. The notes in [`knowledge/lessons`](knowledge/lessons) have approximate timestamps if you want to check a claim.
- It isn't a lawyer, accountant or financial advisor.
- It only knows these 35 videos, not all of YC's advice. The six Paul Graham essays in the curriculum aren't included, because I don't have permission to use them. Some are years old, and notes don't capture everything in a talk.
- The notes were written by AI from automatic captions, which contain mistakes. Doubtful numbers and names are marked in the notes.
- It keeps notes for one startup at a time.
- Claude Opus is recommended. In a small side-by-side test it passed as many questions as Sonnet and made fewer mistakes that could mislead you. Other models are untested.
- It has been tested on macOS, in the terminal and in the Claude desktop app's Code tab, but not yet on Windows. It doesn't run in regular Claude chat.

## Sources and credit

The ideas belong to the speakers and to Y Combinator, who made the talks free to watch. Watch them at [Startup School](https://www.startupschool.org/) and on [YC's YouTube channel](https://www.youtube.com/@ycombinator).

The notes are detailed written summaries, about 47,000 words across 35 talks, with short quotes. Full transcripts are not included. YC and the speakers haven't reviewed or approved them. If you own any of this material and want something changed or removed, please [open an issue](https://github.com/cadesec/startup-mentor/issues).

## License

The code and mentor instructions are under the [MIT License](LICENSE). That license doesn't cover the talks, quotes or lesson notes, and gives you no rights to YC's or the speakers' material.
