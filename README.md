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

The page embeds the GHL form "The Operator Advantage - Signup" (First name, Email, a required "Send me" checkbox with both publications). Its styling is in `ghl/form.css`, pasted into the form's Custom CSS. Two published workflows tag contacts on submit: `pub:ai-operator` / `pub:strategic-operator`, plus `oa-subscriber`. All IDs are in `docs/asset-ids.md`.

No confirmation (double opt-in) email exists yet. The thank-you message tells readers to check their inbox, so one still needs writing and adding to the workflows.

## Still placeholders or open decisions (from the brand brief)

- `/privacy` and `/terms` links point to pages that don't exist yet.
- The cadences (weekly and twice a month) are the brief's proposals. Change the labels in the cards and checkboxes if they shift.
- Meridiann is intentionally not mentioned, since its relationship to the brand is unconfirmed.
- Brand name, publication names, tagline and authorship are still to be confirmed. Check operatoradvantage.io registration and the existing "Operator Advantage AI Newsletter" before launch.
- Whether readers subscribe to each publication separately: the form lets them choose, with both checked by default.
- Use of Todd's list: the brief's list-use and consent questions should be settled before anyone from it is added.
