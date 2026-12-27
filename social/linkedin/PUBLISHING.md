# Raj's personal LinkedIn series: one post a day, one publisher (Raj, Dec 9, 2026)

## What went wrong on Dec 9, 2026
Two Claude sessions in the same account each held a 7:25 AM one-shot scheduled publish for Wednesday Dec 9:
- "Wednesday NPC findings post and Note" (trig_012ino9Ugjoi96EKMvYXotzT), set Dec 7 evening by a chat session (session_01WoQpzxwUQc2PrQLk7GFfwR) after Raj said "yes let's post wednesday". It posted urn:li:share:7536421052629856257 at 7:26 AM.
- The daily series task's own publish (trig_01Fde5KNKACme7zNmwBPxZau, session_01WoQpzy4Bxy6PL3Lc3wBjfV), approved Dec 8 evening. It posted urn:li:share:7536421987368222720 at 7:30 AM.
Neither knew about the other: the evening run never listed scheduled tasks, both checked only log.json, and each logged only after posting, so at 7:25 both saw an empty log. The 7:26 post was deleted on Raj's instruction.

## Rules (every session, every account, every chat)
1. Only ONE post a day on Raj's personal LinkedIn and one daily Ghimire Wall Note.
2. Before scheduling a publish (send_later or any scheduled task) for a date: list the account's scheduled tasks (list_triggers, enabled, one-shot) and read every prompt; if another task already publishes to Raj's personal LinkedIn on that date, do NOT schedule a second one. Tell Raj and let him pick one; disable the other only when he says so. Then run `python3 tools/linkedin_guard.py check DATE`.
3. Right before publishing, in this order:
   a. `python3 tools/linkedin_guard.py claim DATE SESSION "first line"` must print OK (it pulls, checks log.json and locks, writes the lock, pushes, waits 90 seconds and re-checks).
   b. Check list_triggers again for another enabled publish for the same date firing within an hour.
   c. Live check: open https://www.linkedin.com/in/rajendraghimire/recent-activity/all/ (built-in browser, else Chrome) and confirm Raj has no post of his own from the last 12 hours. If no browser can be reached, rely on a and b and say so to Raj.
   If any check fails: do not publish; SendUserMessage and PushNotification Raj.
4. Right after publishing: `python3 tools/linkedin_guard.py done DATE POST_URN`, then append log.json and push at once.
5. Exit code 3 from the guard always means STOP.

## Content rules for every post (Raj, Dec 9, 2026)
- Always tag @Produced Water Society (organization 15980345) in every personal LinkedIn post, whatever the topic, placed in the closing questions line (Raj, Dec 9, 2026), for example "Three questions for the @Produced Water Society community and anyone weighing a project:". Count it in the character budget.
- No self-affiliation lines on LinkedIn (Raj, Dec 9, 2026: his titles are on his profile and such lines sound boastful): never write "I serve as VP of...", "Disclosure: I lead business development at...", or similar. On Substack (daily Notes, article Notes and Ghimire Wall articles) affiliations may appear in the third person only, as a closing author line before the LinkedIn line, for example "The author is VP of Business Development at Badwater Alchemy and VP of the Produced Water Society." Never "I serve as".
- Always tag the people involved in the story (authors, committee and study leads, panelists, speakers, people credited from comments): pick 7 to 10 key people and tag them as person mentions in step 6e. Draft the text so it stays under 2,800 characters WITH those 7 to 10 names and the Substack line included, so there is always room for the tags.
- When Raj took part in the work being covered (a workshop, panel, committee or study), say so in one plain sentence (for example "I was glad to contribute to its technology workshop in September.").
- Spacing (Raj, Dec 10, 2026, from his own edit of the Dec 10 post: "so it looks natural"): put a blank line between every paragraph, before and after any numbered list, after a line that introduces a list or the questions, and between each closing question. Keep a list's items on consecutive lines. Never run two different thoughts on consecutive lines. The Substack Note keeps the same spacing. Check the spacing in the approval text before sending.
- Community comment (Raj, Dec 10, 2026: "make this a step"): right after each post is live, add one comment from Raj that invites the produced water community: one short line in his voice asking for their view (vary it every day, never the same wording), then a blank line and up to 13 tagged people from social/linkedin/community.json (LinkedIn links at most 13 per comment), chosen for the topic and always including recent commenters. Show the comment and the names in the approval message; Raj's "post" covers it. Post it once; check the names link after posting.
- Comments and replies (Raj, Dec 9, 2026): write each one fresh in Raj's own voice and tone. Never echo another commenter's phrasing (several commenters write with AI, so their openings look alike), never reuse the same opening ("Thank you for the tag...") or answer pattern across comments, and do not mirror the commenter's structure point by point. Before posting, compare the draft with the other comments on that post and with Raj's recent replies; rewrite anything that reads the same.

## Cross links on every post, every time (Raj, Dec 10, 2026)
Raj: "add the substack portion on each post everytime and the linked on substack every time".
- Every LinkedIn post Raj publishes (daily posts, series posts, article intros, announcements) ends, just above the hashtag line, with: "Read more on my Substack, Ghimire Wall: https://rajendraghimire.substack.com/". Check for it before approval and again before scheduling or publishing. If LinkedIn adds a link preview card for it, remove the card so the post keeps its own image.
- Every Ghimire Wall article and every Substack Note ends with: "Follow me on LinkedIn: https://www.linkedin.com/in/rajendraghimire/" (after any third-person author line).
- LinkedIn article intros: editing a scheduled article share may drop the article card, so put the Substack line in the intro before scheduling. The article body itself also ends with its Substack link.

## Choice questions always offer a C (Raj, Dec 17, 2026)
Raj: "when we are asking the questions, let's give them an option C something else, as we saw one comment saying C on other posts." Whenever a post (LinkedIn or Substack Note) asks readers to choose between options, add a last option "C: Something else. Tell us in the comments." (or the next letter if there are more options), each option on its own line, and end with "A, B or C?" as its own paragraph.


## Questions always offer a C option (Raj, Dec 27, 2026)
Raj: "for questions, always put C? something else". Every A/B question in a post, Note or first-hour comment adds "C: Something else. Tell us in the comments." on its own line, and the closing line is "A, B or C?" (not "A or B?").
