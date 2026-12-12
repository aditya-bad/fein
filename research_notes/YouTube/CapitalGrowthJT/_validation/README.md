# Validation: can we trust yt-dlp transcripts for Capital Growth?

Status (12-Dec-2026): **pending** — waiting for the user's manual pastes. No analysis of this channel until this passes.

## Baseline (fetched with yt-dlp from the cloud on 12-Dec-2026, frozen in git at commit 835cff0)
| # | Video | Subtitles | Words | Baseline file |
|---|---|---|---|---|
| 001 | Is GOOG A Buy For 2023? — https://www.youtube.com/watch?v=qSBHaD-5W9w | auto-generated | ~1,474 | `../001 - Is GOOG A Buy For 2023 Google Stock Analysis/transcript.md` |
| 002 | Is AMZN A Buy For 2023? — https://www.youtube.com/watch?v=w2sNKgcdnN4 | auto-generated | ~1,194 | `../002 - Is AMZN A Buy For 2023 Amazon Stock Analysis/transcript.md` |
| 034 | How One Number Controls Every Stock You Own — https://www.youtube.com/watch?v=9BCzXUNCeX8 | English track, punctuated | ~2,527 | `../034 - How One Number Controls Every Stock You Own/transcript.md` |

If the user's ZIP (run on their machine) later rewrites these folders, the baseline is still in git history (`git show 835cff0:<path>`).

## Manual pastes (from the user, copied from YouTube's "Show transcript" panel)
Save each as `manual_<NNN>.md` in this folder, verbatim, with the date pasted.

## Comparison method
1. Normalise both texts: lower-case, drop timestamps, `[music]`-style tags and punctuation, collapse spaces.
2. Word-level diff (Python `difflib.SequenceMatcher` on word lists): report % of words matching,
   missing passages, extra passages, and any number that differs (prices, %s, years, tickers).
3. Pass = at least 97% word match AND every number identical. Auto-generated captions may differ in
   punctuation and casing only; that is fine.
4. Record the result here and in memdb (`insight:youtube-transcript-tool`), then the channel may be analysed.

## Result
(not run yet)
