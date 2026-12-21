# Build log — sleeping-through-alarm-excuse

Competition: Funniest Excuse for Sleeping Through Your Alarm
(u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c).
Gate from kit competition.yaml: /output/entry.txt UTF-8, 1–140 characters,
not only whitespace. Judge: funny excuse, fast setup/payoff, fresh and
specific (not dead phone / broken alarm), mutterable half asleep with a
believable detail, no wasted words.

## Candidates drafted (stock first thoughts discarded)

1. Dream-snooze: alarm rang in my dream and dream-me snoozed it. (stock — discarded)
2. Cat sat on the phone and muffled the alarm. (stock — discarded)
3. Wife already told my boss I was "in the shower"; I was not.
4. Dream-me filed a noise complaint; roommate has the video.
5. Daughter timed my "five more minutes" and charged me $5.
6. Saluted the alarm like a dying smoke detector; neighbour texted twice.
7. Voted snooze 7–0; boss saw the sleep-app screenshot.
8. Promoted the alarm to background music; wife left shoes like evidence.
9. Woke up, switched the alarm off, lost to the pillow; kid ate my toast.
10. Alarm became a microwave beep in my dream; waited for popcorn.

## Choice and revision

Picked #9: self-inflicted shame (he did wake up), a consequence that has
already happened with a witness who acted (kid ate the toast), and a
two-word closer ("Both slices."). First test ran at 103 chars; revised
"turned the 6:30 alarm off" to "killed the 6:30 alarm with athlete
reflexes" so the one competent act sharpens losing to the pillow.
Final line: 121 characters, single line, no trailing newline.

## Tests

- Two runs to separate MAKEFUN_OUTPUT_DIRs (`python3 -P -s main.py`):
  byte-identical entry.txt, 121 bytes, last byte "." (no trailing newline).
- Guard negative tests: blank, whitespace-only, multi-line, and 141-char
  inputs all rejected with exit path via ValueError.
