<!-- cfb:begin slug=writing-style version=5 hash=a1c026c9 -->
---
description: write a comment, docstring, doc, README, commit message, PR text, or error or log text, not UI text
---

## Writing style

Write the text that goes into the repo or to other people in Simplified Technical English (from ASD-STE100): code comments and docstrings, docs, READMEs, AGENTS.md and CLAUDE.md, skill and tool descriptions, commit messages, PR descriptions, and error and log messages. A reader must get the meaning at the first reading. Where a kind of text has its own format rules, such as the one-line, lower-case format of a code comment, those rules win. These rules do not apply to code, to quoted logs and output, to text that someone else wrote, or to UI text. UI text is the labels, help text and messages that an app shows its users, and it has its own rules.

- Use the active voice. Use the passive only when the actor is unknown or not important.
- Use plain verbs, not phrasal verbs: "start", not "spin up". "Remove", not "take off".
- Write one instruction in each sentence. Keep an instruction to 20 words or fewer, and a description to 25 words or fewer.
- Do not use semicolons. Make two sentences.
- Do not stack more than three nouns ("fuel pump valve").
- Keep the subject, the verb and the articles. Do not drop words to save space.
- Use a list for three or more steps or conditions. Number the steps when their order matters.
- Keep one topic in each paragraph, with six sentences or fewer.
- Use one word for one thing, and use it every time.
- Use the verb, not a noun made from it: "analyze the log", not "perform an analysis of the log".
- Keep each hedge: "may have failed" stays "may have failed". Do not add a claim that you cannot support.
- Do not put a ticket ID, such as `PLEX-21`, in an error message or a log message.
- Do not use marketing words such as seamless, robust or powerful. Give the measurement instead.
- Use the simple tenses. Use the present perfect only when it adds information, for example "the job has completed".
<!-- cfb:end slug=writing-style -->
