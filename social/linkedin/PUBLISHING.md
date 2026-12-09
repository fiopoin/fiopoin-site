# Raj's personal LinkedIn series: who may publish (Raj, Dec 9, 2026)

On Dec 9, 2026 two Claude sessions each published a post to Raj's personal LinkedIn 4 minutes apart. Raj had one deleted and asked that this never happen again.

## Rule
Only ONE task publishes to Raj's personal LinkedIn profile and posts his Ghimire Wall daily Notes: the fiopoin account's scheduled task "Raj personal LinkedIn daily data post and comment replies" (and the session it resumes at 7:25 AM). Any other session or task, in either Claude account, may draft, research or make charts for this series, but must NOT publish, schedule a publish, or set a send_later that publishes. Hand drafts to Raj instead.

## Lock (required before every publish)
1. `git pull --rebase`, then check `social/linkedin/log.json` for an entry with this date and `"posted": true`, and check `social/linkedin/locks/<date>.json`. If either exists, do not publish. Tell Raj.
2. Create `social/linkedin/locks/<date>.json` with {"date", "session", "claimed_at_utc", "text_first_line"}, commit, `git pull --rebase`, push. If the pull shows a lock for that date written by another session, or the push fails, stop and do not publish.
3. Publish only after the lock push succeeds, then log the post.
