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

### Capturing signups: pick one

**Option A: native GHL form (most reliable).** Build a form in **Sites → Forms** with First name, Email, and two checkbox fields (*The AI Operator*, *The Strategic Operator*). Then replace the `<form class="oa-form">…</form>` block with a GHL Form element, or embed it there. Use a workflow on *Form Submitted* to add tags such as `pub:ai-operator` and `pub:strategic-operator`.

**Option B: the built-in form plus an Inbound Webhook.** Create a workflow with the **Inbound Webhook** trigger, copy its URL into `WEBHOOK_URL` in the page script, and submit one test so GHL maps the fields. The page sends `first_name`, `email`, `publications`, `ai_operator` (yes/no), `strategic_operator` (yes/no), `source` and `page` as form-encoded data. Add a *Create/Update Contact* action and tag by the yes/no fields.
Option B is untested against a live webhook. Because the request is sent with `no-cors`, the page cannot see failures, so confirm the contact appears in GHL after a test signup.

Either way, send a confirmation (double opt-in) email from the workflow. The success message on the page tells readers to check their inbox.

## Still placeholders or open decisions (from the brand brief)

- `/privacy` and `/terms` links point to pages that don't exist yet.
- The cadences (weekly and twice a month) are the brief's proposals. Change the labels in the cards and checkboxes if they shift.
- Meridiann is intentionally not mentioned, since its relationship to the brand is unconfirmed.
- Brand name, publication names, tagline and authorship are still to be confirmed. Check operatoradvantage.io registration and the existing "Operator Advantage AI Newsletter" before launch.
- Whether readers subscribe to each publication separately: the form lets them choose, with both checked by default.
- Use of Todd's list: the brief's list-use and consent questions should be settled before anyone from it is added.
