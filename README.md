# der die das

A small flashcard app for drilling German articles with spaced repetition, plus accusative practice in sentences.
Open it in Safari and use Share, then Add to Home Screen.

- `src/` holds the template, word lists, sentences and rules. Edit these, not `index.html` or `sw.js`.
- `python3 build.py` builds `index.html` and `sw.js`.
- `python3 src/make_audio.py <voice.onnx>` records any missing clips.
- `audio/` holds the recorded clips (Thorsten voice, CC0 dataset, generated with Piper).
- Font: Nunito, see `NUNITO-LICENSE.txt`.

`src/cases.txt` clips are numbered by line. Add new sentences at the end, and delete the matching clip if you change one.
