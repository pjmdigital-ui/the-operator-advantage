# GHL asset IDs: The Operator Advantage

Host: `app.marketingos.app` (MarketingOS white-label of GoHighLevel)

| Asset | Name | ID | URL / notes |
|---|---|---|---|
| Location (sub-account) | Todd Brown Inc. (Lake Worth, FL) | `CyKZoa8GEIYfIBRhbf2S` | https://app.marketingos.app/v2/location/CyKZoa8GEIYfIBRhbf2S/dashboard |
| Media file | oa-logo-icon.png | `6b15de389edb6365998ff2ac` | https://files.leadconnectorhq.com/file/6b15de389edb6365998ff2ac/oa-logo-icon.png |
| Media file | oa-logo-full.webp | `6b15de38ca0ce3ac60b73f98` | https://files.leadconnectorhq.com/file/6b15de38ca0ce3ac60b73f98/oa-logo-full.webp |
| Form | The Operator Advantage - Signup | `VpzU9uEKaDrHo4vEBSkk` | Builder: https://app.marketingos.app/v2/location/CyKZoa8GEIYfIBRhbf2S/form-builder-v2/VpzU9uEKaDrHo4vEBSkk · Live: https://api.marketingos.app/widget/form/VpzU9uEKaDrHo4vEBSkk |
| Custom field (checkbox) | Send me (query key `oa_publications`), options "The AI Operator", "The Strategic Operator" | `pGs8EcGvFKjO2wQMfNV6` | Created by the form's Checkbox element |
| Funnel | The Operator Advantage | `CKMWvcWUoc5ERaUJxAPO` | Not yet assigned to a domain (see below) |
| Funnel step | Home (path `/home`) | `6f051cb1-80db-44f4-8749-f560b3a4c9a3` | One custom code element "OA Landing Page" holding the `OA:BEGIN…OA:END` block. Page **not published** yet |
| Page preview | Home | `En9MVNLEL1eaf3NBj2md` | https://api.marketingos.app/preview/En9MVNLEL1eaf3NBj2md |
| Workflow | OA - Tag The AI Operator subscribers | `44fd6961-ea01-4b16-a2b9-28da1a2f17dd` | Published. Form submitted (OA Signup, Send me = The AI Operator) → tags `pub:ai-operator`, `oa-subscriber` |
| Workflow | OA - Tag The Strategic Operator subscribers | `26d2ad06-90e2-463e-894d-387ffe1d364d` | Published. Form submitted (OA Signup, Send me = The Strategic Operator) → tags `pub:strategic-operator`, `oa-subscriber` |
| Funnel domain | operatoradvantage.io | `2nj4YZcaw3OQgjVXs6IE` | Connected (DNS at Namecheap: A @ 162.159.140.166, CNAME www → sites.ludicrous.cloud). `www` redirects to root |

Form custom CSS is kept in `ghl/form.css`.

## Open items

- **Domain conflict:** the root of operatoradvantage.io already serves another page ("E5 Mission Control" sales page, default page `806514bb-266f-42ec-904b-0cb8cd2530ee`). Our funnel has not been assigned to the domain, so that page is untouched. Decide before switching.
- `lc.operatoradvantage.io` (Email, verification pending) appears in the domain list. It was not set up as part of this build; left as is.
- The tagging trigger has not been tested with a live submission (it would create a real contact).
