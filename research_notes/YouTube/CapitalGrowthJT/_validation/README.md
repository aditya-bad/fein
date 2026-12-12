# Validation: can we trust yt-dlp transcripts for Capital Growth?

Status (12-Dec-2026): **034 PASSED; auto-generated check (001 or 002) still pending.** The user's own full run (ZIP, 12-Dec) gave identical text for 001 and the same 99.2% match for 034, so cloud and local yt-dlp agree. Baseline folders were replaced by the user's run (034 now has the retitled name "If You Don't Understand Interest Rates, You Don't Understand Stocks"); originals stay in git at 835cff0. No analysis of this channel until this passes.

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
Run with `python3 tools/youtube/transcripts/compare.py <transcript.md> <manual_NNN.md>`.

### 034 (punctuated English track) — 12-Dec-2026: PASS
- Words: yt-dlp 2,519 vs manual 2,510; **99.2% of the manual's words match** in order. No missing or extra passages.
- Every number has the **same value** in both. All differences are formatting or spelling of the same speech:
  - "19 percent" (yt-dlp) vs "19%" (panel), 7 times; "one" vs "1"; "home builders" vs "homebuilders"; "half point" vs "halfpoint".
  - yt-dlp "than 2,000" vs panel "$2,000" (dollar sign dropped once); yt-dlp "in 21" vs panel "2021".
  - The panel has errors that yt-dlp gets right: "Bergkshire's" (Berkshire's), "co crash" (COVID crash), "Kevin Worsh" (Warsh),
    and a repeated "7.4% 4%".
- So the two are slightly different caption versions of the same speech; the yt-dlp text is at least as accurate as the panel.
- Strict rule "every number identical as text" fails only on "percent" vs "%" and one "$"; by value, all identical. Judged PASS.

