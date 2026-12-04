# Holiday greetings (Raj, Nov 25, 2026)

A standing tradition: on every major holiday and occasion in `calendar.json`, all four sister publications (FIOPO Intelligence, Carbon Energy Nexus, Utica Midstream, Water Capital Wire) post a greeting graphic in addition to their normal scheduled posts. All brands may post at the same time.

- `make.py <out_dir> <spec.json>` renders `<brand>-<slug>.png` (1080x1350 feed) and `<brand>-<slug>-story.png` (1080x1920) for each brand in spec.messages. Needs all four repos cloned side by side under HOLIDAY_ROOT (default /home/claude). Motifs: harvest, fireworks, snow, lanterns, crescent, lights, blooms, drops, earth, stars, candles (Hanukkah: nine freestanding candles, no menorah), kites (Dashain), tihar (diyas and marigold garland).
- Every brand has its own layout so the four posts never look copy pasted (Raj, Nov 25, 2026): FIOPO Intelligence is a centered sunrise card with the art in glowing arcs above the text; Carbon Energy Nexus is a light editorial page with the art inside its benzene ring; Utica Midstream is a navy industrial card with a condensed caps headline and a crude, gas and water pipe rack across the bottom; Water Capital Wire is centered serif type over layered waves. Keep them distinct when editing. The script prints "WARNING layout overflow" if text hits the footer or the headline is too wide; shorten and rerun.
- Graphics go to each repo at `social/holidays/<slug>.png` and `<slug>-story.png`, so they are served at https://<site>/social/holidays/<slug>.png.
- Copy: one short message per brand (under about 170 characters), in that brand's voice, warm, respectful and plain. No em or en dashes as punctuation, no politics, no jokes about any faith or culture, no religious imagery beyond the neutral motif. Never name the owner or FIOPO LLC.
- After posting, set "posted": true on that entry in calendar.json.
- Follow any "tone" or "note" field on a calendar entry.
