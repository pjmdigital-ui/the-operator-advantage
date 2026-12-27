---
name: ai-operator-email
description: Build, test and schedule the weekly "The Operator Advantage | The AI Operator" list email in GoHighLevel, in the house format Paul approved (Issue #1 style). Use whenever Paul hands over the next issue of The AI Operator or any weekly list email for the Todd Brown list.
---

# The AI Operator weekly email

Paul sends one issue a week to the Todd Brown list. He supplies the copy. Your job is to put it in the house format, build it in GoHighLevel, test it, and schedule it once he says go.

## Rules (from Paul, every issue)

1. Send only from the Todd Brown list location in GoHighLevel (Todd Brown Inc., location ID in `docs/asset-ids.md`), to everyone: Build segments, Smart list "All Openers" **OR** Tag "oa-subscriber", so new operatoradvantage.io signups who haven't opened an email yet still get it (Paul, Dec 20, 2026: "I want everyone to receive the email").
2. Use the house format below: Code editor, 18px text, bold numbered steps, links on words, no bare URLs.
3. Paste Paul's copy word for word.
4. Sender name: **Paul Mascetta (Todd Brown's Partner)**. Sender email: **paul@marketingfunnelautomation.com**. GoHighLevel tends to switch these back to Todd Brown / support@, so check them right before every test and right before scheduling.
5. Subject and preview text exactly as Paul gives them. Subjects start with "[The Operator Advantage]".
6. Send a test first to **paulmascetta@gmail.com** and **pjmdigital@gmail.com**. Confirm the pjmdigital copy arrived and looks right.
7. Wait for Paul's go before scheduling.
8. Schedule for **Sunday at 8:30 PM Eastern** unless Paul names another time. **Never send after 10:45 PM Eastern.**
9. Record the campaign in `docs/asset-ids.md` and push.
10. After the send, add the issue to the website archive and the new-subscriber catch-up email (see "After the send: archive" below). Paul asked for this on Dec 22, 2026.

## The house format (required)

Paul compared a plain-editor build with Issue #1 and said Issue #1 was better: bigger, easier-to-read text, bold steps, and links on words instead of bare URLs. Every issue follows that format:

- **Built in the Code editor**, not the plain or design editor. This holds even when the instructions that come with the copy say "plain-text editor". Paul's format feedback (Dec 13, 2026) overrides that line.
- Every line of copy is its own paragraph: Arial, 18px, line-height 1.5, 16px gap below, inside a 640px-wide wrapper.
- First line: **The Operator Advantage** in bold, then " | The AI Operator, Issue #N".
- **Every numbered step headline ("1. ...", "2. ...") is bold.** Nothing else is bolded unless Paul's copy marks it.
- **No bare URLs.** Each URL is removed and the words just before it become the link, for example "Get them here: https://..." becomes "<a>Get them here</a>." and "...skills library: https://..." becomes "<a>The Operator Advantage skills library</a>."
- Copy is pasted word for word. Don't edit Paul's wording.
- **Last line, added by the script:** "Missed an issue? Read every past issue here." linking to https://operatoradvantage.io/ai-operator. Paul approved this footer on Dec 22, 2026. It is the one line that isn't his copy.

`tools/ai_operator_html.py` does all of this:

```bash
python3 tools/ai_operator_html.py emails/<date>-ai-operator-issue-N.txt emails/<date>-ai-operator-issue-N.html
```

Save the plain-text body as `emails/<date>-ai-operator-issue-N.txt` first. The script stops if a URL is not at the end of its line; fix that line by hand. Look over the bold lines and links it produced before you build.

Reference: `emails/2026-12-06-ai-operator-issue-1.html` (Issue #1) and `emails/2026-12-13-ai-operator-issue-2.html` (Issue #2).

## Build in GoHighLevel

The location, list and sender are recorded in `docs/asset-ids.md` (rows "OA - The AI Operator #N"). As of Issue #2:

1. Marketing > Emails > Create campaign > Blank > **Code editor**. Select all, delete, paste the HTML, save.
2. Name it `OA - The AI Operator #N (<Mon D>)`.
3. Send or schedule. Recipients: **Build segments**: row 1 Smart List is "All Openers", click **OR**, row 2 Tag is "oa-subscriber". Click **Add more** for row 3: Tag **Is Not** "all-skills", joined with **AND** (Paul, Dec 27, 2026: don't mail All Skills buyers). The count must drop by the number of all-skills contacts (27 on Dec 27, 2026). Set Advanced Conditions to "Yes, include them". Check the OR is really an OR: switch to AND and the count drops to a handful (5 on Dec 20, 2026), switch back to OR and it must be at least the All Openers count (6,597 on Dec 20, 2026). Stop and ask if it is far off.
4. Sender name `Paul Mascetta (Todd Brown's Partner)`, sender email `paul@marketingfunnelautomation.com`, plus Paul's subject and preview text. GoHighLevel tends to switch the sender back to "Todd Brown" / support@. Read all four fields back before every test and again right before scheduling.
5. Save the draft.

## Test, then wait for Paul's go

- Send a test to **pjmdigital@gmail.com** and confirm it arrived by reading that inbox (the Gmail connector reads it). Also send to any address Paul's instructions name (for example paulmascetta@gmail.com), which you can't read.
- Check the received copy: sender, subject, preview, bold steps, links on words.
- Tell Paul what you checked and ask for his go. Do not schedule or send without it.

## Schedule

- After Paul's go: Schedule tab, Sunday 8:30 PM Eastern unless he says otherwise. Confirm the time zone shown is Eastern.
- The AM/PM box defaults to the current half of the day. Scheduling in the morning leaves it on AM: open it (right of the time) and pick PM, then read it back before clicking Schedule.
- Never send after 10:45 PM Eastern.
- Read the sender fields and the recipient count once more before you confirm.

## Record it

Add or update the campaign's row in `docs/asset-ids.md`: campaign ID, list and count, subject, preview, sender, tests, scheduled time, and the body file. Commit and push to the working branch.

## After the send: archive

Every sent issue goes on the website and into the catch-up email. Do this after the campaign has gone out (not before: the archive should match what was sent).

1. In `skills/build.py`, add a line to `ISSUES`: `(N, "<Month D, YYYY>", "<subject without [The Operator Advantage]>", "<date>-ai-operator-issue-N.html")`. Run `cd skills && python3 build.py`. That rebuilds:
   - `skills/ai-operator.html` (the index at /ai-operator, newest first),
   - `skills/ai-operator-N.html` (the new issue page) and `ai-operator-<N-1>.html` (its "next" link now points to issue N),
   - `emails/drip-archive.html` (the catch-up email's list of issues).
   Check `git diff`: only those files should change.
2. In GoHighLevel, funnel "The Operator Advantage" (ID in `docs/asset-ids.md`): open any AI Operator issue step and click **Clone Funnel Step**, then **Clone step in this funnel**. On the clone's Publishing tab set the name `AI Operator Issue N` and the path `/ai-operator-N`, then click **Update step**. Reload and read both fields back.
3. Open the clone in the page builder and replace the custom code block with the part of `skills/ai-operator-N.html` that runs from `<style>\n@import` up to the `OA:END` comment. In the page's **SEO** settings, set the title and description from that file's `<title>` and meta description. Save, reload, check the code length matches, then **Publish**.
4. Do the same paste (no new step) for the index page and for issue N-1's page, so the index lists the new issue and N-1 gets its "Issue #N →" link.
5. Check https://operatoradvantage.io/ai-operator-N and /ai-operator live, at phone size, with a cache-busting `?nc=` query: right title, H1, and issue text.
6. Workflow "OA - Back issues drip" (published): open the **Archive email** step, switch the editor to code view, paste `emails/drip-archive.html`, save the step and the workflow. Send a test to pjmdigital@gmail.com and confirm in that inbox that the new issue is listed, the text is Arial 18px and there are gaps between paragraphs. The workflow editor rewrites `<p>` styles, which is why that file puts the font on `<span>`s and uses blank `<p><br></p>` lines.
7. Record the new step and page IDs in `docs/asset-ids.md`, commit and push.
