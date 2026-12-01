# Synthetic Chat Export Study

This offline Python study exports a built-in fictional conversation with two possible replies. It shows how to preserve alternative turns in the complete history while presenting a single active conversation.

```sh
python -B chat_export.py
python -B -m unittest -v
```

Use Python 3.10 or later. The demo uses the standard library and takes no input.

| Output | Meaning |
| --- | --- |
| `active_branch` | Readable turns from the conversation root to the selected tip, in conversation order |
| `history` | All readable turns, including alternate replies, in input order |
| `skipped` | Identifiers of turns whose text is missing |

A turn with missing text can still connect two readable turns. An unknown turn or repeated turn on the selected path prevents a partial export. The [notice](NOTICE.md) records the study's provenance.
