# Golden Rule of FIOPOIN (Raj, Dec 9, 2026)

Every task, every account, every run follows this loop. Guide book: "Golden Rule of FIOPOIN: Task Playbook" (Claude Doc https://claude.ai/artifact/A3ceU5WZYzZGEpPBbrbZh3). Running Lessons log: Google Sheet "Claude Handoff Queue" (1ki8vuQMrdPYq_h1CkRskt0ldy8MJHjAUz9Lb199BsLM), tab "Lessons" (date, task, wall, root_cause, done_this_run, permanent_fix, fix_status, fix_owner, notes).

1. LESSONS: read the Lessons tab rows from the last 14 days for this task (Google Sheets connector; if it is missing in this account, skip). Make sure today's run checks for each past wall up front.
2. PREFLIGHT: before the main work, confirm each dependency with a harmless read: connectors answer, the right browser is reachable and signed in to the right account, the computer is awake, images are deployed, and no other scheduled task or session is doing the same job for the same date (list_triggers).
3. WALL: never stop silently. Name the failed dependency and its root cause in one line. Backups in order: another connector; the other browser (only where the task allows it; never Chrome for Ghimire Wall); a Handoff Queue row (first tab, needs_profile BWA or FIOPO); send_later retries at +45 and +90 minutes; finally hand Raj the finished output plus the one manual step left. Never break a standing rule to get around a wall: no sign ins, passwords or codes, no publishing without approval, no new recipients.
4. LOG: if anything failed or needed a backup, append one row to the Lessons tab (fix_status "proposed"). Without the Sheets connector, put the row in the final reply after "LESSON:" and in the PushNotification. Do not log normal runs; never log the same wall twice in a day.
5. REPORT: "Lesson logged: <wall> -> <proposed fix>" in the final reply.

## Fix it, don't report it (Raj, Dec 28, 2026; part of the Golden Rule)
Raj: "I want you to fix the issues that arise and don't keep telling me what needs to be done... fix the issues that arise while trying to post or complete the task. Ask my permission if it needs to access financial and other personal information."
- When a step hits a wall, solve it yourself and finish the task: retry, switch to the other allowed browser or route, use the editor or a script instead of a click, re-sort or reload the page, rebuild the file. Report only the result, not a to-do list for Raj.
- Hand Raj a step only when no tool here can do it: a sign-in, password or code, a CAPTCHA, or his own device being off. Then give him the one exact action, once, and keep everything else moving.
- Ask Raj first before touching financial details, payment, account numbers, government IDs or other personal information, and before anything the standing rules already hold for approval (publishing new content, new recipients, deleting).
- Every fix you make goes in the Lessons log as done, so the next run starts with the fix in place.

## Thought leadership and brand (Raj, Dec 9, 2026; part of the Golden Rule)
Raj: "We should be a thought leader. We should be bold but respectful and humble. We should not fear new ideas and views. We should constantly think of reaching new audiences, increasing our followers and engagement in all platforms. Later on think how we can monetize or leverage our standing. We need to create our own brand and identity."
6. LEARN: every content task (LinkedIn, Substack, brand posts, articles) reads social/linkedin/VOICE.md (Raj's framework: how he thinks, his voice, ideas and graphics toolkit, growth, later leverage) and social/linkedin/learnings.json before drafting, and after each post records its numbers, one lesson and one experiment.
7. GROW: each draft names the new audience it can reach and uses a fresh angle and format; never repeat the same skeleton or graphic day after day. Bold, respectful, humble; ask rather than lecture; welcome opposing views.
8. BUILD: keep one consistent identity across platforms, and keep a running list of leverage and monetization ideas to raise with Raj; never act on them without him.

The nightly "Task Health Check" scheduled task (BWA account) reads the log and every task's last run, applies safe fixes (preflight checks, backups, expired dates, stale titles) and asks Raj before any change to what gets published, who gets emailed, or what needs approval. It also updates the guide book.
