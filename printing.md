# Printer research, proofing and delivery

## Find a printer for the actual destination

Start with the city and country where the book should arrive. The recipient may live elsewhere than the person ordering. Use the local storefront, local currency and local-language searches. Check regional photo labs, independent printers and larger services that ship to that city. Aim for three genuinely feasible options when available. Explain any shortfall.

1. Define one comparison basket. Use the requested quantity, defaulting to one, page count, size, orientation, binding, paper, cover finish and arrival deadline. If unspecified, label a reasonable benchmark and keep it consistent.
2. Check current official product, template, price, delivery and promotion pages. Record the check date. Verify one-copy availability, custom artwork on every page, cover control and accepted uploads. Link a real product photo or sample gallery showing the binding or finished pages. Label mockups and unavailable evidence.
3. Confirm delivery to the destination separately from national availability. Distinguish dispatch from arrival. Include production time, transit, order cutoff, weekends and holidays when relevant. Give a range and indicate whether the seller guarantees it. Mark postcode-dependent quotes as estimates until verified.
4. Calculate the delivered price using the configured book, extra pages, mandatory charges, tax where applicable, verified discounts and shipping. Avoid counting tax twice. Show original currency and state any exchange rate date. Leave unknown charges explicitly unknown. Compare the nearest allowed page count if the service requires increments.
5. Check promotion dates, eligible product, region, minimum spend, account restrictions, excluded upgrades and whether the promotion requires an automatic layout. Report a public offer as advertised. Only label it cart-verified after applying it to the exact book and seeing the resulting price. When selection depends on a code and the cart requires artwork, explain the dependency before committing to the format.

Use a compact table with links in each row. Split into two tables if needed on a phone.

| Printer and product | One copy and custom design | Format, paper and binding | Upload and sample photo | Regular price and promotion | Shipping and total | Production, transit and arrival |
| --- | --- | --- | --- | --- | --- | --- |
| Product link | Minimum, editable cover and pages | Actual dimensions and page count | Template and gallery links | Currency, code, expiry, verification | Method, cost, taxes and delivered price | Destination, date range and confidence |

Recommend the best match for the user's priorities. Name the main trade-off, such as a cheaper glued binding hiding details at the fold. If browsing is unavailable, provide the comparison structure and mark live price and delivery as unverified. Keep private photos out of research queries.

## Translate the product into a layout

Record trim size, supplied canvas size, bleed on each edge, safe margins, gutter, color profile, pixel targets, file limits, accepted file types and whether the editor takes single pages, spreads or PDFs. Get the specific cover template with spine width, hinges, wrap, orientation and barcode zone. Recheck it after changing page count or paper.

- Compute pixels for each axis as `round((trim_mm + bleed_before_mm + bleed_after_mm) * ppi / 25.4)` when the vendor supplies measurements instead of pixel dimensions. For example, 210 mm plus 3 mm per side at 300 ppi gives 2551 pixels. Use vendor pixel specifications where available. Check effective resolution after cropping. Resizing a small source cannot restore detail.
- Separate the visible trim from expendable background. Extend scenery into bleed. Keep faces, fingertips, animal tails, hidden clues and text inside the safe area. Inspect the gutter even with layflat binding. Check for reflected or repeated details at the edge of extended artwork.
- Distinguish cover panels, inside covers, endpapers and numbered pages. Inspect both blank sides in the chosen editor. If the user requested endpapers, check whether content can be placed and retained in the saved preview. If unsupported, propose separate interior pages and explain any price or pairing change before adding them.

### Count by placement

For a left-to-right book with 20 interior scenes and two printable inside covers, a reader PDF can have 24 pages. The printer may charge for 20 interiors and take 23 files when one wrap contains both covers. A spread PDF in this example has 13 views. The front cover stands alone, the dedication faces scene 1, scenes 2 and 3 face each other, scene 20 faces the collage, and the back cover stands alone. Adapt this calculation to the actual binding and reading direction.

## Preflight and export

Keep a private ordered list of approved files. For individual raster uploads, optionally use [preflight.py](preflight.py) as described in the [README](README.md#optional-file-check). It checks exact dimensions, order, missing slots, approval flags and identical files. Use visual inspection for near duplicates, anatomy, focus and trim. A changed revision needs a fresh review.

Export only requested formats. Keep upload assets separate from the reader edition. For a local reader PDF, remove bleed, separate wrap panels without the spine, preserve approved resolution and use bookmarks. A lighter screen copy can pair facing pages. Render every PDF page, compare the sequence with the approved list and inspect the opening, last spread, small type and critical edges at full size. Keep review-only changes out of production files until approved.

## Upload and check the cart when authorized

1. Use the selected provider, correct account and existing project if one exists. Inspect the cart before adding anything. Send only approved, necessary exports. Keep the source album, credentials and unused family references private.
2. Use manual layout for finished artwork. Switch off automatic cropping, enhancement and paid color correction when appropriate for approved art. Disclose any changed defaults. Skip unrequested upgrades. Wait for uploads to finish and verify the thumbnail before each placement.
3. Save and reopen the project preview. Check every spread, cover, barcode, endpaper, margin and quality warning. Count numbered scenes and copies separately. Unused versions in the upload gallery do not establish a duplicate. Investigate actual placements and offer a contact sheet if confusion persists.
4. Verify the configured product, quantity, add-ons and discount again after edits. Reapply lost codes and check the fresh total. Compare available shipping methods and estimated arrival dates. If a price changes, explain why. Never substitute another product silently.
5. Report the saved state and any unverified physical-print assumptions. A request to upload or test a discount ends before order submission or payment. Keep any purchase subject to separate authorization. Never expose a private project URL in a public report.
