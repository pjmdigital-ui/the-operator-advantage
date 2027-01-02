# GHL asset IDs: The Operator Advantage

Host: `app.marketingos.app` (MarketingOS white-label of GoHighLevel)

| Asset | Name | ID | URL / notes |
|---|---|---|---|
| Location (sub-account) | Todd Brown Inc. (Lake Worth, FL) | `CyKZoa8GEIYfIBRhbf2S` | https://app.marketingos.app/v2/location/CyKZoa8GEIYfIBRhbf2S/dashboard |
| Media file | oa-logo-icon.png | `6b15de389edb6365998ff2ac` | https://files.leadconnectorhq.com/file/6b15de389edb6365998ff2ac/oa-logo-icon.png |
| Media file | oa-logo-full.webp | `6b15de38ca0ce3ac60b73f98` | https://files.leadconnectorhq.com/file/6b15de38ca0ce3ac60b73f98/oa-logo-full.webp |
| Media file | paul-mascetta-headshot.jpg (Paul's photo, sales page byline and signatures) | `6b15fe10671301f3092dcc0d` | https://files.leadconnectorhq.com/file/6b15fe10671301f3092dcc0d/paul-mascetta-headshot.jpg |
| Form | The Operator Advantage - Signup | `VpzU9uEKaDrHo4vEBSkk` | Builder: https://app.marketingos.app/v2/location/CyKZoa8GEIYfIBRhbf2S/form-builder-v2/VpzU9uEKaDrHo4vEBSkk · Live: https://api.marketingos.app/widget/form/VpzU9uEKaDrHo4vEBSkk |
| Custom field (checkbox) | Send me (query key `oa_publications`) | `pGs8EcGvFKjO2wQMfNV6` | Removed from the form on Dec 6 (one list for now); the custom field itself still exists |
| Funnel | The Operator Advantage | `CKMWvcWUoc5ERaUJxAPO` | On operatoradvantage.io |
| Funnel step | Home (path `/home`) | `6f051cb1-80db-44f4-8749-f560b3a4c9a3` | One custom code element "OA Landing Page" holding the `OA:BEGIN…OA:END` block. Live at https://operatoradvantage.io/ (domain default page, set Dec 6) and https://operatoradvantage.io/home. Signups get tag `oa-subscriber` and are included in the weekly Sunday email |
| Page preview | Home | `En9MVNLEL1eaf3NBj2md` | https://api.marketingos.app/preview/En9MVNLEL1eaf3NBj2md |
| Workflow | OA - Tag subscribers | `44fd6961-ea01-4b16-a2b9-28da1a2f17dd` | Published. Form submitted (OA Signup) → tag `oa-subscriber` → "Welcome email" (`emails/welcome.html`, added Dec 6 after Paul approved the test) |
| Workflow | OA - Back issues drip | `f3c3a77d-59de-4da1-9327-7aec7e10fa98` | PUBLISHED Dec 22 with Paul's OK (confirmed after reload). Tag added `oa-subscriber` → wait 2 days → "Archive email" (`emails/drip-archive.html`), subject "[The Operator Advantage] Catch up on every past issue", preview "Every issue of The AI Operator, in one place.", sender Paul Mascetta (Todd Brown's Partner) / paul@marketingfunnelautomation.com. Links to /ai-operator. Test arrived in pjmdigital Dec 22. Paul chose one link email over three back-issue emails. Workflow quick-compose rewrites every <p> to Verdana 16px with no margins: put the font on spans and use blank <p><br></p> lines between paragraphs |
| Workflow | OA - Tag The Strategic Operator subscribers | `26d2ad06-90e2-463e-894d-387ffe1d364d` | **Draft** (its filter used the removed field). Kept for when the publications launch |
| Funnel | The Operator Advantage - All Skills | `AbA21x48wzH4QYXHwKFw` | Sales page for all 82 skills. On operatoradvantage.io, published |
| Funnel step | All Skills (path `/all-skills`) | `5cfffaa0-e7b5-49b7-a8ff-907eb2e726a2` | One custom code element "All Skills Sales Page" holding the `skills/index.html` block. Live at https://operatoradvantage.io/all-skills. Dec 21: mobile hero made smaller (headline 26px, eyebrow 11px, lede 18px), re-pasted, published and checked live at iPhone size |
| Page preview | All Skills | `WTdRwYkPUzFGqlj8n9nO` | https://api.marketingos.app/preview/WTdRwYkPUzFGqlj8n9nO |
| Funnel step | Thank You (path `/all-skills-thank-you`) | `fbf8a84e-1b0a-4950-bd24-24b1ec794e3e` | One custom code element "All Skills Thank You" holding the `skills/thank-you.html` block. Live at https://operatoradvantage.io/all-skills-thank-you. Set by Paul as the Stripe payment link's after-payment redirect |
| Page preview | Thank You | `WGdN7DiKqaEof9G5pU7e` | https://api.marketingos.app/preview/WGdN7DiKqaEof9G5pU7e |
| Stripe payment link | All Skills, $297 | `4gM9AU6X15Ua7DF6bM0ZW0d` | https://buy.stripe.com/4gM9AU6X15Ua7DF6bM0ZW0d (both buy buttons and the header link) |
| Funnel domain | operatoradvantage.io | `2nj4YZcaw3OQgjVXs6IE` | Connected (DNS at Namecheap: A @ 162.159.140.166, CNAME www → sites.ludicrous.cloud). `www` redirects to root. Default page: The Operator Advantage / Home (was E5 Mission Control / Sales Page, which had stopped serving) |

Form custom CSS is kept in `ghl/form.css`.

## Open items

- **Domain conflict:** the root of operatoradvantage.io already serves another page ("E5 Mission Control" sales page, default page `806514bb-266f-42ec-904b-0cb8cd2530ee`). Our funnel has not been assigned to the domain, so that page is untouched. Decide before switching.
- `lc.operatoradvantage.io` (Email, verification pending) appears in the domain list. It was not set up as part of this build; left as is.
- The tagging trigger has not been tested with a live submission (it would create a real contact).

## Weekly list email (Sunday 8:30 PM ET)

| Asset | Name | ID | URL / notes |
|---|---|---|---|
| Email campaign | OA - The AI Operator #1 (Dec 6) | `6b160c0bbd04d6228706d3e4` | Sent Dec 6, 2026 at 8:53 PM ET to smart list "All Openers" (6,492 contacts). Subject "[The Operator Advantage] 6 things AI is running in my business right now", preview "What I'm actually doing with AI in my business this week", from Paul Mascetta (Todd Brown's Partner) `<paul@marketingfunnelautomation.com>`. Tests checked in pjmdigital@gmail.com first. HTML: `emails/2026-12-06-ai-operator-issue-1.html` |
| Funnel step | Privacy (path `/privacy`) | `858e21d7-8358-4a03-804c-66d844b6a35f` | Page `G8lKRknAqPbS2uvDU5u4`, in funnel "The Operator Advantage". Custom code element "Privacy Policy" holding the `skills/privacy.html` block. Live at https://operatoradvantage.io/privacy |
| Email campaign | OA - The AI Operator #2 (Dec 13) | `6b1ecea735d591a12ca1e728` | Code editor, house format (18px Arial, bold numbered steps, links on words; see `.claude/skills/ai-operator-email`). Smart list "All Openers" (6,560 contacts on Dec 13). Subject "[The Operator Advantage] The upsell that didn't take more time", preview "Four things I worked on with AI this week, that you can steal.", from Paul Mascetta (Todd Brown's Partner) `<paul@marketingfunnelautomation.com>`. Tests sent Dec 13 to pjmdigital@gmail.com (arrived) and paulmascetta@gmail.com. Paul approved the test; scheduled Dec 13 for Sun Dec 13, 2026 8:30 PM ET (shows as Dec 14 01:30 UTC, status Scheduled). HTML: `emails/2026-12-13-ai-operator-issue-2.html` |
| Email campaign | OA - The AI Operator #3 (Dec 20) | `6b284017850bf0dd150531ed` | Code editor, house format. Body `emails/2026-12-20-ai-operator-issue-3.html` (from the .txt; links use Paul's own link words). Subject "[The Operator Advantage] Four AI moves from this week (steal these)", preview "Four things I worked on with AI this week, and the exact prompts to steal them.", from Paul Mascetta (Todd Brown's Partner) `<paul@marketingfunnelautomation.com>`. Tests sent Dec 20 to pjmdigital@gmail.com (arrived, checked) and paulmascetta@gmail.com; "12-skill" changed to "13-skill" at Paul's request and re-tested (arrived). Paul approved; scheduled Sunday Dec 20, 2026, 8:30 PM US/Eastern to Build segments: Smart list "All Openers" OR tag "oa-subscriber" (6,597 contacts; AND gives 5, so OR is confirmed), "include contacts who start matching" on. Changed at Paul's request at 7:30 PM ET; reloaded and still set. Campaign list shows Scheduled |
| Email campaign (draft, superseded) | OA - The AI Operator #2 (Dec 13), plain-editor version | `6b1ecce735d591a12ca1c363` | First build in the plain editor. Paul preferred the Issue #1 format, so it was rebuilt as `6b1ecea735d591a12ca1e728`. Do not send this one |
| Email campaign (draft) | OA - Welcome email (test draft) | `6b161850ad8f2a3294e1c03a` | Welcome email for new signups, `emails/welcome.html`. Used only to send the test to pjmdigital@gmail.com (Dec 6). Approved by Paul and added to the signup workflow on Dec 6 |
| Funnel step | Terms (path `/terms`) | `39822923-ab86-4304-b588-f936e3987ed5` | Page `TEHZst9bEzcEQEybPioq`, in funnel "The Operator Advantage". Custom code element "Terms of Use" holding the `skills/terms.html` block. Live at https://operatoradvantage.io/terms |
| Funnel step | AI Operator Archive (path `/ai-operator`) | `369f1f39-3f48-477a-b192-6f5eea653322` | Page `1hsh1ocdiKYK34wT8L5P`, in funnel "The Operator Advantage", cloned from Privacy. Custom code block from `skills/ai-operator.html` (built by `skills/build.py`, ISSUES list). Live at https://operatoradvantage.io/ai-operator, checked Dec 22 |
| Funnel step | AI Operator Issue 1 (path `/ai-operator-1`) | `43104eef-40f2-4fe1-af99-6054c3890ba4` | Page `6UuYmAYQ9XmI5D7KAvfA`, `skills/ai-operator-1.html`. Live, checked Dec 22 |
| Funnel step | AI Operator Issue 2 (path `/ai-operator-2`) | `b2f80742-d3bb-45bb-adb4-f4d63ca300ef` | Page `JmZthfMZvsnLTYNx96oy`, `skills/ai-operator-2.html`. Live, checked Dec 22 |
| Funnel step | AI Operator Issue 3 (path `/ai-operator-3`) | `9a873ac9-7302-43b9-8194-28fc379d50d1` | Page `XaKDmTWbVaC2TOzpVkQ9`, `skills/ai-operator-3.html`. Live, checked Dec 22 |
| Funnel step | AI Operator Issue 4 (path `/ai-operator-4`) | `d627f95b-fd36-4fad-b590-cd13df3248d9` | Page `vDkaQQqfdXU4AfXc88hZ`, `skills/ai-operator-4.html`. Cloned from Issue 3, published Dec 27; SEO title set. Index and Issue 3 pages republished with the Issue #4 entry and link. Checked in GHL preview (live site blocks this container) |

## Members area: Skills Roadmap lessons (added Dec 7, 2026)

Portal: https://members.operatoradvantage.io. Each set's Start Here ends with "Your Skills Roadmap": the set's roadmap infographic, the steps in order, tips, and the full seven-set roadmap. Both PNGs are also attached files. Source: `members/roadmap/` (`data.py` content, `gen.py` images, thumbnails and lesson HTML).

| Set | Product | Roadmap lesson (post ID) |
|---|---|---|
| E5 | 1f1d1def-3d29-4c04-9686-7f12a0fa3323 | 0c79eb36-9ca1-4e47-be57-64059b9a3211 |
| Copy | 45fd92a7-4216-4b7e-b6eb-d3da5a6a4a06 | 1a1b9c33-a852-4a58-96aa-fa1046f9be49 |
| WOMP | 1bdc7d5e-0ad7-4042-9de9-e9c53f9618f6 | ec836fb0-15af-475a-b7d7-08e65e4814ac |
| Strategy | 32a6966b-e8f1-4736-b910-7de0358394fe | 2caeab13-f378-4124-b433-ca3c895c5d6a |
| Funnel | afcb8617-baa1-46c1-b260-25b49afc3933 | a72d6028-9935-41e8-9950-b10388e2f1a4 |
| Builder | ea6b70cf-f023-4548-8c7a-500adc9448ef | a3a13deb-725f-4011-966f-d01315fa8416 |
| Course | 07cf4ff1-4004-4627-a900-c2cb12fa10ce | 1ba5918b-57df-411d-a489-61cb926e45cf |

The seven Start Here welcome lessons now point to the roadmap, and their support email was changed from the old support@meridiann.io to support@operatoradvantage.io.

## E5 Skills, sold on their own (added Dec 8, 2026)

$97 for the 17 E5 skills only. Copy from Paul: `skills/e5-sales-letter.md`; thank-you copy: `skills/e5-thank-you.md`. Both built by `skills/build.py` (`e5.html`, `e5-thank-you.html`).

| Type | Name | ID | Notes |
|---|---|---|---|
| Funnel step | E5 Skills (path `/e5-skills`) | `af9990b9-0991-4eed-ae81-7b755ad32230` | In funnel "The Operator Advantage - All Skills". Page `CA8tCpHvnWqfYD6gS2bM`, custom code element "E5 Skills Sales Page". Live at https://operatoradvantage.io/e5-skills |
| Funnel step | E5 Thank You (path `/e5-skills-thank-you`) | `33b699da-2866-4f76-bade-9600ce984604` | Page `L2e0eI4yt9gXG1wlgl3i`, custom code element "E5 Skills Thank You". Live at https://operatoradvantage.io/e5-skills-thank-you |
| Stripe payment link | E5 Skills, $97 ("E5 Skills Package") | `cNi3cw1CH2HYgab1Vw0ZW0e` | https://buy.stripe.com/cNi3cw1CH2HYgab1Vw0ZW0e (both buy buttons and the header link; live Dec 9, 2026, checkout verified at $97.00). Its after-payment redirect must be https://operatoradvantage.io/e5-skills-thank-you, and the Stripe webhook must add the tag `e5-skills` (not `all-skills`) |
| Workflow | E5 Skills: Grant Library Access | `4cc5843a-e49f-4105-90a2-79f3707bb1fe` | Published. Tag `e5-skills` added → Course grant offer "E5 Claude Skills Library" |
| Membership offer | E5 Claude Skills Library | `0bad4a15-36e8-4698-8862-1f7192911f95` | Checked Dec 8: contains only the product "Operator Advantage E5 Skills" (`1f1d1def-3d29-4c04-9686-7f12a0fa3323`) |

For comparison, All Skills: tag `all-skills` → workflow "All Skills: Grant Library Access" (`2432e128-c6bf-4c6d-ab96-09b0764761b4`) → offer "Operator Advantage All Skills" (`ad4dc92c-f714-4c94-ab62-06fa7ee9056b`, all seven products). Buyers' contacts are created by the Stripe webhook integration (contact shows "Created by: INTEGRATION"), which adds the tag.

## Content Engine Skills, sold on their own (added Dec 20, 2026)

$97 for the 13 Content Engine skills. Copy: `skills/content-engine-sales-letter.md`; thank-you copy: `skills/content-engine-thank-you.md`. Both built by `skills/build.py` (`content-engine.html`, `content-engine-thank-you.html`). Skills live in `meridiann-skills` under `sets/content/`.

| Type | Name | ID | Notes |
|---|---|---|---|
| Funnel step | Content Engine Skills (path `/content-engine`) | `20a9b7c0-26fb-4548-bb10-60e7fa0a4368` | In funnel "The Operator Advantage - All Skills" (`AbA21x48wzH4QYXHwKFw`), cloned from the E5 step. Page `1DoRYklvrYiwyAorOk5z`, custom code element "Content Engine Skills Sales Page". Published and checked live Dec 20 at https://operatoradvantage.io/content-engine. Buy buttons point to the Stripe link below |
| Funnel step | Content Engine Thank You (path `/content-engine-thank-you`) | `93fc8303-15aa-484c-8d33-862e639cb4af` | Page `YR34PwZdD2DZLgdzjSd5`, custom code element "Content Engine Thank You". Published and checked live Dec 20 at https://operatoradvantage.io/content-engine-thank-you |
| Membership product | Operator Advantage Content Engine Skills | `06437d6b-44c5-4b65-ac64-aa98f5a3541e` | Start Here (Welcome, Install) plus 13 lessons with zips, thumbnails and starter prompts. Also added to the All Skills offer |
| Membership offer | Operator Advantage Content Engine Skills (free) | `4779bae9-3db6-4dd0-8102-6becdeeeaa02` | Published |
| Workflow | Content Engine Skills: Grant Library Access | `401ab78f-e751-4cff-97f6-f109a12ad4f0` | Published. Tag `content-skills` added → Course grant offer above |
| Stripe payment link | Content Engine Skills, $97 ("Content Distribution Skills") | `5kQ3cweptciy8HJ0Rs0ZW0f` | https://buy.stripe.com/5kQ3cweptciy8HJ0Rs0ZW0f, on all three buy links (live Dec 20, 2026; checkout verified at $97.00). Its after-payment redirect must be https://operatoradvantage.io/content-engine-thank-you, and the Stripe webhook must add the tag `content-skills` |

How buyers get tagged (checked Dec 20, 2026): on a recent All Skills buyer, the contact's Activity shows "1 tag(s) added, By Public API, all-skills". So a tool outside GoHighLevel receives the Stripe payment and adds the tag through GoHighLevel's API. No GoHighLevel workflow uses a Stripe, payment or webhook trigger, and the code isn't in this repo. That tool is the Stripe webhook in the e5-campaigns repo (Cloudflare Pages project e5-campaigns). It maps by Stripe product ID; the Content Engine rule (product `prod_VqWx5dfpv4B4QN` adds the tag `content-skills`) went live Dec 20, 2026 (pjmdigital-ui/e5-campaigns#85). The webhook sends no email; access comes from the GoHighLevel workflow and the members area welcome.

Members-area emails (Memberships > Client Portal > Settings > Email Settings > Courses) use the email templates "Operator Advantage: Welcome and Sign In" (`6b160699b5055c2b9b55a964`, for new accounts) and "Operator Advantage: Access Unlocked" (`6b16069a9e9e5d84818448fb`, for existing members). Both had an empty subject, so GoHighLevel sent its defaults ("Welcome", "New Offer Access Granted"). On Dec 20, 2026 the subjects were set to "Your Operator Advantage account is ready" and "Your Operator Advantage skills are unlocked" (Template settings, gear icon). Not yet confirmed in a real send.

## Keap list (Todd's old list), checked Dec 20, 2026

- Todd's "email list attached" zip (Dec 3) holds 27 GoHighLevel import logs from Oct 23, 2026: 25,956 contacts, all "Created". They are already in this location (5 random addresses checked). It is not the full ~82,000 list; the older contacts were not imported.
- Location total: 26,389 contacts. Smart lists: "2 - Warm (opened 365d)" = tag `keap-opened-365d`, 14,485; "3 - Cold (no-engagement 365d)" = tag `keap-no-engagement-365d`, 7,416; "All Openers" = Last email opened date is not empty, about 6,600.
- Warm split: 4,112 have opened an email from this account (already get the weekly email); 10,373 never have.
- November warm-up already ran: "What happened to Todd Brown?" sent Nov 12-25 in batches of 1, 50, 100, 250, 500, then 1,000 a day (about 9,600 sends), tagged `warmup-d1..d7` (Nov 13-19) and `unengaged-b1..b8` (Nov 20-25), plus `unengaged-clickers-2026-11-27`. Other tags: `warm-list`, `keap-clicked-365d`, `keap-marketable-candidate`, `keap-migration-2026-10-23`.
- Resend of Issue #3 to non-openers: "Resend email to Unopened", subject "Did you see these 4 AI moves?", scheduled Mon Dec 21, 2026 8:30 PM ET (test arrived in pjmdigital@gmail.com Dec 20).
- Warm contacts per November send tag (Dec 20 count): warmup d1-d7 = 26, 63, 161, 322, 636, 655, 479 (2,342); unengaged b1-b8 = 553, 535, 532, 542, 558, 531, 526, 2,728 (6,505). Total 8,847, so about 5,600 Warm contacts are in no November batch. b8 (2,728) is larger than any single November campaign (max 1,000 recipients), so part of it may never have been sent.
- Issue #3 resend results (checked Dec 22): sent Dec 21, 2026 8:32 PM ET to 3,391 non-openers; 269 opened (7.9%), 6 clicked, 1 reply, 2 unsubscribed, 1 hard bounce, 0 spam. Original by then: 6,283 delivered, 3,017 opened, 192 clicked, 12 unsubscribed.
- "What happened to Todd Brown?" results (checked Dec 22), date: delivered / opened / hard bounced. Warm-up: Nov 12: 1/1/0; Nov 13: 48/31/2; Nov 14: 101/67/1; Nov 15: 250/173/4; Nov 16: 501/300/12; Nov 17: 997/570/29; Nov 18: 994/597/28; Nov 19: 710/408/24. Unengaged batches: Nov 20: 983/173/34; Nov 21: 995/231/28; Nov 22: 1,014/290/24; Nov 23 AM: 1,060/280/32; Nov 23 PM: 1,518/291/67; Nov 24: 1,167/268/29. Total 10,339 delivered, 3,680 opened (36%), 314 hard bounces (3.0%), 41 unsubscribed, 2 spam. No send after Nov 24, so the Nov 25 tags (b6, b7, b8) were likely never sent.

## Holiday Bonus Event (Dec 26, 2026 to Thu Jan 1, 2027, 11:59 PM ET; earlier Jan 4 date was wrong)

| Type | Name | ID | Notes |
|---|---|---|---|
| Funnel step | Holiday Bonus Event, `/holiday` | `ec11bba2-e824-4dc4-9567-917b3416681a` | Funnel "The Operator Advantage". Page `tzytlJFyKbO1cypWuzFm`. Published Dec 26; SEO title set. Source `skills/holiday.md`. After Jan 4: redirect to the All Skills page |
| Product | Offer to Live in a Day Skills | `c31545aa-4706-419f-a94f-b62cd04398cb` | Tag `launch-skills`, workflow `d02c81f0-06f5-43bd-89e4-df33fd6b65a8` |
| Product | List Revival Skills | `61266ffa-a164-435f-8f7a-bbe74ac8d9b3` | Tag `list-revival-skills`, workflow `e6b93609-30d9-4560-b7ae-d60fdbc8733f` |
| Product | Client Support Skills | `8391553e-96e1-4e13-a11b-43442aa8b82d` | Tag `support-skills`, workflow `575241ca-8829-4ba2-899d-180267b22558` |
| Product | Conversion Continuum Skills | `c9e24b50-6365-481e-9a1e-bf382fe35f46` | Tag `continuum-skills`, workflow `32a81315-7a7c-4cb5-925a-0763fd1db683`. Method by Todd Brown, used with permission |
| Offer | The Holiday Bonus Pack | `e97d922b-b5b7-4582-b8a6-2a8e53db331e` | The four new products |
| Workflow | Holiday Bonuses 2026: Grant Library Access | `8325dfd6-99e8-4449-9eb8-c86b90ccd6c1` | Published. Triggers: tag `holiday-bonus-2026`, tag `e5-skills` ("E5 buyer"), tag `content-skills` ("Content Engine buyer") → grant The Holiday Bonus Pack. **After Jan 4 11:59 PM ET: delete the E5 buyer and Content Engine buyer triggers** |
| Offer | Operator Advantage All Skills | `ad4dc92c-f714-4c94-ab62-06fa7ee9056b` | Now holds all 12 products (the four new sets join permanently, Paul Dec 26). Adding products to an offer does NOT give them to people who already hold it |
| Offer | Your December Skills Update | `c625635e-3cf2-43fe-9266-5dde354db200` | Four new sets + Content Engine, for All Skills owners who bought before those were in All Skills |
| Workflow | All Skills December 2026 Update: Grant Access | `09f0075e-39ef-422a-ad6a-67152091bd5f` | Published. Tag `all-skills-update-2026-12` → grant Your December Skills Update. Tested on Paul's contact Dec 26: unlock email arrived, library showed all 12 sets |
| Email campaign | Holiday launch | `6b30166c9c85c42dd4e4e6de` | Subject "[The Operator Advantage] Four new Claude skill sets, free for the holidays". Preview "Same prices. Buy any skill package before January 4 and get four new skill sets free." Sender Paul Mascetta (Todd Brown's Partner) / paul@marketingfunnelautomation.com. Body `emails/2026-12-26-holiday-launch.html`. Tests arrived in pjmdigital Dec 26 (2:34 and 3:24 PM ET). Scheduled at Paul's go for Dec 26, 2026, 8:30 PM US/Eastern to All Openers OR tag `oa-subscriber` (6,611 contacts), include new matches = Yes. Listed as "Untitled campaign name" |

Each membership grant to an existing member sends the "Your Operator Advantage skills are unlocked" email, which names the offer ("<offer title> is now unlocked").

Dec 26, 2026, 3:07 PM ET: tag `holiday-bonus-2026` was added to every buyer (24 All Skills owners plus the 1 E5-only buyer) from outside this session; the Holiday Bonuses workflow granted The Holiday Bonus Pack and each got an unlock email. 3:22 PM ET, at Paul's go: this session added `all-skills-update-2026-12` to the 23 other All Skills owners (Paul's contact was the test), granting Your December Skills Update (adds Content Engine) and a second unlock email. Launch email test re-sent to pjmdigital at 3:24 PM ET and arrived.

Holiday promo email rule (Paul, Dec 26): early emails indirect (no offer pitch); direct offer emails only on the last three days (Dec 30, 31, Jan 1). Page says "limited time only" with no date until Dec 30. The direct launch campaign `6b30166c9c85c42dd4e4e6de` was **paused** Dec 26 3:47 PM ET before it sent; its copy is kept for the final three days.

| Email campaign | Holiday indirect #1 (rejected draft, do not send) "How I'm waking up a cold list" | `6b30288c18e8961eb7172b16` | Paul rejected it Dec 26: wrong direction and no link |
| Email campaign | Holiday indirect #1 "Something special for the holidays" | `6b302b939c85c42dd4e74342` | Paul's wording: something special, all my Claude skills plus four unreleased sets, "Get the full scoop here" linking to /holiday. Preview "All my Claude skills, plus four sets I've never shared with anyone." Body `emails/2026-12-26-holiday-indirect-1.html`. Tests arrived Dec 26 (pjmdigital, plus paulmascetta at Paul's ask). Paul approved; scheduled Dec 26, 2026, 8:30 PM US/Eastern to All Openers OR `oa-subscriber` (6,612). Listed as "Untitled campaign name" |

Holiday page Dec 26: "limited-time offer" added to the top bar and eyebrow and through the page (packages intro, bonuses heading, closing section, P.S.); buyer lines now say the bonus sets are already in members areas. Republished.
Holiday page Dec 26 (later): every deadline date removed at Paul's instruction; page says "limited time only". Add the Jan 1 deadline on Dec 30. The paused direct email still says January 4 and must be rewritten before use. Remove the E5/Content Engine triggers from workflow `8325dfd6` after Jan 1, 11:59 PM ET.

| Email campaign | Holiday teaser #2 "In case you missed it" | `6b3128448449addca0c8caa0` | Preview "Every Claude skill I've built, plus four sets I've never shared." Link /holiday, no date. Body `emails/2026-12-27-holiday-teaser-2.html`. Test arrived in pjmdigital Dec 27 10:02 AM ET. Not scheduled: waiting for Paul's go |

Holiday send schedule (Paul, Dec 27): 8:30 AM and 8:30 PM US/Eastern every day until Jan 1. The Dec 27 8:30 AM send was missed.

| Email campaign | Holiday teaser #2 sent | `6b3128448449addca0c8caa0` | Sent now at Paul's go, Dec 27 10:19 AM ET, to All Openers OR `oa-subscriber` (6,613). |
| Email campaign | OA - The AI Operator #4 (Dec 27) | `6b312d32ef708b28cf46fd2f` | Subject (option 1 of Paul's 3) "[The Operator Advantage] Four AI moves from this week (+ our holiday bonus)". Preview "Four things I worked on with AI this week, the exact prompts to steal them, and four free bonus skill sets for the holidays." Body `emails/2026-12-27-ai-operator-issue-4.html`. Tests to pjmdigital (arrived 10:23 and 10:33 AM ET) and paulmascetta. Scheduled at Paul's go for Dec 27, 2026, 8:30 PM US/Eastern (shows Dec 28 01:30 UTC) to All Openers OR `oa-subscriber` (6,613). Archive update (ISSUES line, /ai-operator-4 page, index, issue 3 next link, drip archive email) after the send. |

Dec 27: Paul asked to exclude All Skills buyers from mailings. Issue #4 (`6b312d32ef708b28cf46fd2f`) now goes to (All Openers OR `oa-subscriber`) AND Tag Is Not `all-skills`: 6,586 contacts (27 all-skills contacts removed), still Dec 27 8:30 PM ET. Teaser #2 had already sent to the old segment. Use the same three rows for every later send.

Issue #4 sent Dec 27, 8:35 PM ET (shows Dec 28 01:35 UTC). Archive updated Dec 27: /ai-operator-4 page, index, Issue 3 next link, and the "OA - Back issues drip" Archive email (lists Issue #4; workflow still published; test arrived in pjmdigital).

| Email campaign | Holiday teaser #3 (subject "[Inside] The 4 AI skills I've never shared", Paul's wording) | `6b32942ede3c2cf3f8895c38` | Preview "A quick look at the four skill sets I've never shared." Link /holiday, no date. Body `emails/2026-12-28-holiday-teaser-3.html`. Tests to pjmdigital (11:55 and 11:58 AM ET) and paulmascetta. Sent now at Paul's go, Dec 28 12:07 PM ET, to (All Openers OR `oa-subscriber`) AND Tag Is Not `all-skills`: 6,584 (31 all-skills contacts removed) |

Promo subjects don't use the [The Operator Advantage] prefix (Paul, Dec 28); the weekly issue keeps it. all-skills tag count: 27 on Dec 27, 31 on Dec 28; the exclusion must drop the count by the live tag count.

| Email campaign | Holiday teaser #4 "[Inside] Why campaigns go quiet on day 4" | `6b330e43d96940e833af3acc` | Preview "The fix Todd Brown built, now a set of Claude skills." Link /holiday, no date. Body `emails/2026-12-29-holiday-teaser-4.html`. Tests to pjmdigital (8:35 and 8:39 PM ET) and paulmascetta. Sent now at Paul's go, Dec 28 9:06 PM ET, to (All Openers OR `oa-subscriber`) AND Tag Is Not `all-skills` (31 removed) |

Holiday deadline changed Dec 28 (Paul): ends **Thu Dec 31, 2026 at midnight Pacific** (2027-01-01 08:00 UTC). Copy says "December 31 at midnight" (no time zone). Direct emails start Dec 29. Page countdown built in `skills/build.py` (CDTIMER/CDBLOCK placeholders in `skills/holiday.md`). Published Dec 28 11:12 PM ET with the Dec 31 midnight date, timers (top bar + box) to midnight Pacific, and "What's included" lists for All Skills, E5 and Content Engine. Checked in GHL mobile preview.
| Email campaign | Holiday direct #1 "[Ends Thursday] 4 free skill sets with any package" | `6b33320a3bf228b6878fbe29` (current: price-stays-same lines removed at Paul's ask, preview "Buy any package before December 31 at midnight and get all four free."; test arrived Dec 28 11:08 PM ET; earlier `6b33312f402c859cb3d262a1` adds "Grab your package here" CTA after the deadline line and after a P.S.; older drafts `6b333047402c859cb3d23f33` and `6b332f751163b5085590581c`: do not send) | Preview "Same prices. Buy any package before December 31 at midnight and get all four free." Links: first sentence, packages line, deadline line. Body `emails/2026-12-29-holiday-direct-1.html`. Tests to pjmdigital (arrived Dec 28 11:00 PM ET) and paulmascetta. **Sent** Tue Dec 29, 8:35 AM ET (scheduled Dec 28 11:39 PM ET). Audience: Smart List All Openers OR Tag oa-subscriber AND Tag Is Not all-skills, 6,615 to 6,584 (31 excluded = live tag count). (Earlier draft `6b332f751163b5085590581c` with the Jan 1 date: do not send.) |
| Email campaign | Holiday direct #2 "[Time Sensitive] The skill set I used to launch my packages" | `6b335b76019c900796a5629f` | Preview "From offer idea to live, paid and delivered in one day. Free with any package until December 31 at midnight." Spotlights Offer to Live in a Day. Only the words "The holiday bonuses" are linked in the opening sentence (Paul). Tests to both, pjmdigital arrived Dec 29 2:05 AM ET. **Sent now** Tue Dec 29, 9:07 PM ET (Paul: "Send"). Audience: All Openers OR oa-subscriber AND Tag Is Not all-skills, 6,616 to 6,584 (32 excluded = live tag count). Superseded drafts: `6b335a300664b53ef9598449`. |

Holiday page countdown now has a Seconds box (Days/Hours/Minutes/Seconds), label "This offer is closing down in", republished Dec 29 ~2 AM ET.
| Email campaign | Holiday direct #3 "[Heads Up] Got old contacts you stopped emailing?" | `6b351bed20f859f4a20ea133` | Preview "The skill set that gets you emailing them again. Free with any package until tomorrow at midnight." Spotlights List Revival. Tests to both; pjmdigital arrived Dec 30 9:58 AM ET. **Sent now** Wed Dec 30, 12:03 PM ET (Paul: "Yes send now"). Audience: All Openers OR oa-subscriber AND Tag Is Not all-skills, 32 excluded. Remaining brackets OK'd by Paul: [Tomorrow at Midnight], [Final Day], [Last Call]. |
| Email campaign | Holiday direct #4 "[Tomorrow at Midnight] How I answer customer emails in a minute" | `6b353b35063e23dcdb926bc0` | Preview "Paste in the email, get a reply in your voice. Free with any package until tomorrow at midnight." Spotlights Client Support. Tests to both. **Sent now** Wed Dec 30, 8:29 PM ET (Paul: "Yes"; the schedule page only offers the current UTC date, so it was sent live at 8:30 instead). Audience: All Openers OR oa-subscriber AND Tag Is Not all-skills, 6,619 to 6,584 (35 excluded = live tag count). |

Dec 30, 2026 access check (Paul asked): one Dec 26 All Skills buyer never got login details. The offer had been granted by "All Skills: Grant Library Access"; the cause was email DND, because the buyer clicked unsubscribe on the holiday email 13 minutes before buying, which blocks member-area emails too. Fix at Paul's OK: email DND off, Client portal "Send reset link" (toast "Password reset email sent"), email DND back on. Member-area emails don't appear in the contact's Conversations. All 13 skills buyers since Dec 26 (10 All Skills, 3 E5) hold their offers. Scheduling note: after 7 PM ET the schedule page defaults to the next day (UTC) and typing a date doesn't change it; use Send now at the time instead.
| Email campaign | Holiday direct #5 "[Final Day] The holiday bonuses end tonight" | `6b35e3da20f859f4a22b8cb3` | Preview "The last of the four free skill sets, built on Todd Brown's work. Gone at midnight." Spotlights The Conversion Continuum. Tests to both. **Sent** Thu Dec 31, 8:35 AM ET (scheduled Dec 31 12:18 AM ET). Audience: All Openers OR oa-subscriber AND Tag Is Not all-skills, 35 excluded = live tag count. |
| Email campaign | Holiday direct #6 "[Last Call] The holiday bonuses end at midnight" | `6b35ece3b2274494d5314ab7` | Preview "Your last chance to get all four free skill sets with any package." Recap of all four sets. Tests to both. **Sent now** Thu Dec 31, 9:05 PM ET (Paul: "Yes send it now"). Audience: All Openers OR oa-subscriber AND Tag Is Not all-skills, 42 excluded = live tag count. (A first build attempt timed out and may have left an empty draft.) |

Dec 31: the buyer from the Dec 30 access check logged in with Google sign-in, and said the reset email never arrived. Likely cause: email DND went back on about two minutes after the reset, and any reset they requested themselves was sent while DND was on.

Jan 1, 2027: /holiday now shows a "This Offer Has Closed" screen once the countdown ends (2027-01-01 08:00 UTC = Dec 31 midnight Pacific), at Paul's ask instead of a redirect. Built in `skills/build.py` (closed section + `html.oa-closed` CSS; the script adds the class on load after the deadline, or live when an open page's timer hits zero). Button "See My Skill Packages" goes to /all-skills; header buy link hidden. Republished Jan 1 12:45 PM ET; preview shows the closed screen. Still open: remove the E5 buyer and Content Engine buyer triggers from workflow `8325dfd6-99e8-4449-9eb8-c86b90ccd6c1` (needs Paul's OK).

Jan 1, 2027: evergreen 3-day price timer built (NOT published). `skills/build.py` EVERGREEN list: All Skills $297 → $397, E5 $97 → $147, Content Engine $97 → $147. First visit to any of the three pages sets cookie + localStorage `oa_deadline` (first visit + 72h, shared across pages; `?oastart=<ISO time>` in a link sets the deadline to that time + 72h when it is earlier). While it runs: today's prices, current Stripe links, timer under the eyebrow. After: prices swap to the higher ones, timer hides, buy links switch to the "later" links. E5 regular price anchor changed $197 → $147 (copy in `e5-sales-letter.md`); after the timer E5 hides the regular-price line, "introductory price" and the "will sell for" sentence. Waiting on: 3 Stripe payment links at $397 / $147 / $147 on the same Stripe products as the current links (Paul). Contact-level deadline (approved by Paul Jan 2, 2027):
  - Contact custom field **OA Price Timer Start** `eCBfJbkpRmZOBb3eHDLz`, TEXT, merge key `{{contact.oa_price_deadline}}` (key kept from the field's first name). Holds the contact's first skills-page view as ISO UTC, e.g. `2027-01-02T01:33:59.348Z`.
  - Workflow **Skills Pages: Save Price Timer Start** `596f2a29-aa12-4e2f-8bf9-72fc26d2404a`, DRAFT. Trigger: Funnel/website pageview, funnel "The Operator Advantage - All Skills" (free trigger; Paul chose it over the premium inbound webhook). If/else "OA Price Timer Start is empty" → Update contact field = Right now › Date and time (ISO 8601). Re-entry off. Tested on Paul's test contact (value saved, then cleared).
  - Publish the workflow at the same moment as the pages, not before, or early visitors' clocks start before they see a timer.
  - Email links to the skills pages should add `?oastart={{contact.oa_price_deadline}}` so the contact's deadline follows them to any device.
