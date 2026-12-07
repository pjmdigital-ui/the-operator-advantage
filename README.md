# The Operator Advantage — landing page

Landing and signup page for **operatoradvantage.io**, presenting the parent brand and its two newsletters:

- **The AI Operator** by Paul Mascetta (weekly, practical AI)
- **The Strategic Operator** by Todd Brown (twice a month, strategy and execution)

`index.html` is a standalone preview. Open it in a browser to see the page.

## Branding

- Logo: `assets/logo-full.webp` (full lockup with tagline), cropped to `assets/logo-icon.png` (OA chip mark, also used as the favicon).
- Colors: background `#04040e`, panels `#0a0920` / `#0e0c26`, gradient `#b44cff → #7b6bff → #14c8ff`, white text.
- Type: Montserrat ExtraBold, uppercase, for headings (the closest web font to the logo); Inter for body text.

## Putting it into MarketingOS (GoHighLevel)

1. In the location, go to **Sites → Funnels** (or **Websites**), create a one-step funnel, and add a full-width section with a **Custom Code / Custom HTML** element.
2. Copy everything in `index.html` between the `OA:BEGIN` and `OA:END` comments into that element. All styles are scoped under `.oa`, so they don't affect the rest of the funnel.
3. Set the section padding to 0 and the page background to `#04040e`.
4. Upload `assets/logo-icon.png` and `assets/logo-full.webp` to **Media Storage**, then replace the two `assets/...` image paths in the pasted code with their Media Storage URLs. The relative paths only work in the local preview.
5. Connect the domain: **Settings → Domains**, add `operatoradvantage.io`, set the DNS records GHL gives you at your registrar, and point the funnel step to `/`.

### Capturing signups (built: native GHL form)

For now the page presents one list and does not mention the two publications. The page embeds the GHL form "The Operator Advantage - Signup" (First name, Email). Its styling is in `ghl/form.css`, pasted into the form's Custom CSS. The published workflow "OA - Tag subscribers" tags every submission `oa-subscriber`. All IDs are in `docs/asset-ids.md`.

No confirmation (double opt-in) email exists yet. The thank-you message tells readers to check their inbox, so one still needs writing and adding to the workflow.

## Still placeholders or open decisions (from the brand brief)

- `/privacy` is live (from `skills/privacy.md`, built by `skills/build.py`). `/terms` still points to a page that does not exist.
- Meridiann is intentionally not mentioned, since its relationship to the brand is unconfirmed.
- Brand name, publication names, tagline and authorship are still to be confirmed. Check operatoradvantage.io registration and the existing "Operator Advantage AI Newsletter" before launch.
- The two publications are held back for now: no publication names on the page, no choice in the form.
- Use of Todd's list: the brief's list-use and consent questions should be settled before anyone from it is added.

## All Skills sales page and thank-you page (`skills/`)

- `skills/index.html`: the sales page for The Operator Advantage All Skills (82 skills plus future ones, one payment of $297), from Paul's letter in `skills/sales-letter.md`.
- `skills/thank-you.html`: the page after checkout, with access instructions, from `skills/thank-you.md`.

Edit the copy in the `.md` files (layout and styles in `skills/build.py`), then run `python3 skills/build.py`. The block between `OA:BEGIN` and `OA:END` of each page goes into that page's GHL Custom Code element.

The buy buttons go to the Stripe payment link (`CHECKOUT` in `build.py`). Before taking orders:
- Stripe's after-payment redirect is set to https://operatoradvantage.io/all-skills-thank-you.
- Access: Paul set up a GHL workflow (separately) that grants members-area access on purchase. A test purchase on Dec 7 appeared to work.
- The set values in the value stack ($497, $397, $297, $297, $97, $197, $197; total $1,979) were proposed by Claude and need Paul's sign-off. The build checks the stated total matches the sum.
- 30-day guarantee; a refund ends members-area access, so whoever refunds must also remove the access the purchase workflow granted.
- Both pages are live: https://operatoradvantage.io/all-skills and https://operatoradvantage.io/all-skills-thank-you (funnel "The Operator Advantage - All Skills", see `docs/asset-ids.md`).
