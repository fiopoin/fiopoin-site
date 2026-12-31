# Raj's daily LinkedIn post and Ghimire Wall Note: what can go wrong and the backup for each (Raj, Dec 9, 2026)

Raj, Dec 9, 2026: "make sure we don't go through the same cycle every morning... think forward what else could happen and plan ahead. have the task ready if it hits a wall and have a backup plan to complete the task." Every run of the daily task reads this file and follows it.

## Evening preflight (before sending the draft for approval)
Check each item and put one "Readiness" line per item in the approval message (OK, or the exact fix Raj needs to make tonight):
1. Built-in browser reachable (Claude_Browser tools present and a navigate works).
2. Built-in browser signed in to Substack as rajendraghimire (https://substack.com/api/v1/user/profile/self shows that handle).
3. Built-in browser signed in to LinkedIn as Raj (https://www.linkedin.com/in/me/ lands on /in/rajendraghimire/, not an authwall).
4. Chrome reachable and signed in to LinkedIn as Raj (backup for comments, replies and person tags).
5. Zapier LinkedIn connection works (a harmless GET, for example an organization lookup, returns 200).
6. Chart hosted: https://fiopoin.com/social/linkedin/<date>.png deployed (newest "pages build and deployment" run for its commit succeeded).
7. No other publish for the date: python3 tools/linkedin_guard.py check <date> and list_triggers (see PUBLISHING.md).
Known cause of sign outs (Dec 8 to 9, 2026): the built-in browser keeps separate sign ins per Claude account signed into the desktop app. If a site is signed out, tell Raj: keep the Claude desktop app signed in to the account that runs this task overnight, open the browser panel and sign in to Substack and LinkedIn as himself. Never sign in, type a password or a code.

## Morning failures and backups
| Wall | Backup, in order |
|---|---|
| Built-in browser unreachable at 7:25 (computer asleep, app closed) | The LinkedIn post does not need it (Zapier is cloud). Publish on time. For the Note and person tags, schedule retries (send_later) at +45 min, +90 min and 11:30 AM. At each retry check again; when it works, do only the pending steps. After the last retry, send Raj the exact Note text and the chart to post himself, and the list of people to tag. |
| Built-in browser signed out of Substack | Never use Chrome (brand account). Message Raj once with the fix, schedule the same retries, then fall back to sending him the Note text and chart. |
| Built-in browser signed out of LinkedIn | Use Chrome for replies, person tags and live checks. |
| Chrome unreachable | Use the built-in browser for LinkedIn steps. If both are down, retries as above; person tags can wait, they are added by editing the post later the same day. |
| Zapier call errors | Do not retry blindly. Check Raj's activity page (either browser) for the post. If absent, retry once. If the image URL is the issue, use post_member_image_base64. If the connection is expired, send Raj the reconnect link from the error and the exact text plus chart to post by hand, and PushNotification. |
| Chart not deployed | Use post_member_image_base64 with the local PNG. |
| A mention is rejected | Retry once without that mention and tell Raj. |
| Guard says STOP (another post or lock for the date) | Do not publish. Tell Raj what exists and wait. |
| Raj has not replied "post" by 7:25 | SendUserMessage plus PushNotification with the final text; publish as soon as he replies, until 11:00 AM; then the draft lapses. |
| Raj edits wording after approval | Show the exact final text and get "post" again. Edit a live post in the browser editor (keeps person tags), not through the API (an API commentary update drops person mentions). |
| git push conflict | git pull --rebase and push again; never force push. |
| Article Note: article not live by 9:00 AM | Skip and tell Raj. |

## Track pending work
After the 7:30 publish, write "pending": [...] on the day's log.json entry for every step not yet done (note, person_tags, article_note, replies). Each retry clears what it finishes. The evening run reads yesterday's entry and finishes or reports anything still pending before drafting.

## Thought leadership loop (Raj, Dec 9, 2026)
Every run: read VOICE.md and learnings.json before choosing the topic; in the evening run, update learnings.json with the last 7 days of post numbers from the activity page (impressions, reactions, comments, reposts) and the follower count, add one lesson and one experiment, and add any new insight about Raj's thinking to VOICE.md section 3. Mention the lesson and the planned experiment in one line of the approval message.

## Briefs for upcoming posts
Before drafting, read social/linkedin/briefs/<post date>.md if it exists and follow it (Raj's direction for that day). Briefs never hold private details; the repo is public.

## Golden Rule of FIOPOIN
Also follow GOLDEN-RULE.md at the repo root every run (Lessons log read at the start, one Lessons row for any wall).

## Lesson (Dec 19, 2026): Note with chart when the composer cannot attach a file
Wall: Dec 17 and 18 Notes sat pending for a day because the built-in browser pane has no file upload and page scripts were blocked after a fresh Substack sign-in. Fix that worked once scripts ran again: from a substack.com tab in the signed-in built-in browser (never Chrome), fetch the chart from fiopoin.com, POST it as a data URL to /api/v1/image, turn the returned url into an attachment with POST /api/v1/comment/attachment {url, type: "image"}, then POST /api/v1/comment/feed {bodyJson (ProseMirror doc: one paragraph per blank-line block, hard_break inside lists, link marks on URLs), attachmentIds, replyMinimumRole: "everyone"}. No link card is added. Check the profile Notes feed before and after so it posts once.


## Produced Water Society page: react to every post (Raj, Dec 27, 2026)
Raj: "make sure all post posted via produced water society official page we either like, celebrate or love accordingly". Every run (evening and morning), react from Raj's personal LinkedIn to each Produced Water Society page post (organization 15980345) from the last 7 days that has no reaction yet. Celebrate: exhibitor or sponsor spotlights, welcomes, awards, milestones. Love: holiday and community greetings. Like: news, data, event promotion and everything else. Never change a reaction Raj already gave. React as Raj, never as the page: open the post at linkedin.com/feed/update/<urn>/ (the company page redirects admins to the admin view), check the identity selector next to the reaction button shows Raj, then read the button's aria-label "Reaction button state" to confirm. Chrome is the LinkedIn browser when the built-in one is signed out. List the posts with the Zapier LinkedIn GET https://api.linkedin.com/rest/posts?q=author&author=urn:li:organization:15980345 (header LinkedIn-Version 202610). Reactions need no approval message; report only failures.

Raj's LinkedIn person URN (Zapier publish result, Dec 28, 2026): urn:li:person:FRdPsQB45w. The Zapier LinkedIn connection cannot read or create reactions (partnerApiReactions permission refused, Dec 28), so PWS reactions need a browser.

## Standing reference corrected: disposal capacity (Raj, Dec 31, 2026)
Raj: "basin wide capacity is not the gap is not the right wording" and "b3 said we will be running out of space". This replaces the task prompt's standing reference "basin-wide capacity is not the gap" (the RUNBOOK wins where it differs). Use instead: B3 Insight's 1H 2026 Permian Water Market Outlook (release Nov 23, 2026, https://www.b3insight.com/permian-water-market-faces-shifting-disposal-capacity-and-investment-needs-through-2036/) projects Delaware Basin disposal demand will exceed available capacity beginning in 2029, with a shortfall of 7.9 million bpd by 2036; the Midland Basin keeps substantial capacity overall with localized constraints. Pressure and seismicity limits are already local. Re-check for a newer B3 or TXPWC figure before reuse.

## Lesson (Dec 31, 2026): before deleting a post, save who reacted and commented
When a post is deleted and reposted, first open its reactions list and comments and save every name to the day's log.json entry. Once a post is deleted, LinkedIn no longer shows who reacted, so they cannot be told about the repost.
