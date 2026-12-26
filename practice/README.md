# Practice questions as JSON

There is one file for each exam. The practice pages (`core-1/practice-questions.md`, `core-2/practice-questions.md`), the practice test in `docs/index.html` and the last part of the PDF and EPUB files all come from these two files.

After a change, run `python3 scripts/build.py` (no other software is necessary) and commit the new files too.

## Format

```json
{
  "domain": "d2",
  "stem": "The question. Use `backticks` for commands and file names.",
  "code": { "lang": "text", "text": "optional output or script under the question" },
  "options": {
    "a": "The correct option",
    "b": "A wrong option",
    "c": "A wrong option",
    "d": "A wrong option"
  },
  "answer": ["a"],
  "explanation": "{a} is right because ... {b} is wrong because ..."
}
```

- Write the correct option first. The build mixes the options, divides the correct answers evenly between the letters, and changes `{a}` into the final letter.
- `domain` is an id from the list `domains` in the same file.
- A question with two answers has two letters in `answer`, five options, and "(Select TWO)" in the text.

## Rules for new questions

- Write the question yourself. Never copy from the real exam, from paid tests or from other websites.
- Describe a real situation at work, and give only the facts that the reader needs.
- Keep all options about equally long, or the longest one gives the answer away.
- Explain every option, also the wrong ones.
- Check each fact on the page of the maker or in CompTIA's objectives.
