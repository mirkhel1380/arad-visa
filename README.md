# Arad Visa — آراد ویزا

A Persian RTL visa and travel guidance website for Iranian applicants, with destination guides, service explainers, a visa-type guide, eight articles and a consultation-message composer.

## Build

Run `python3 scripts/build.py`. The generated static website is in `docs/`. Publish GitHub Pages from `main` → `/docs`. Canonicals and sitemap target `https://mirkhel1380.github.io/arad-visa/`.

Edit original Persian content in `content.py`, shared templates and the homepage in `scripts/build.py`, and styling/behavior in `docs/styles.css` and `docs/app.js`.

## Content and sources

The thirteen destination guides cover UAE, Schengen, UK, Canada, China, India, Australia, Turkey, Netherlands, Germany, Portugal, France and Brazil. Additional destination content is maintained in destinations_extra.py. The destination picker is generated from the same data as the guides. Turkey guidance explains the short-visit visa exemption for Iranian passport holders. Each guide links to official sources and displays its editorial review date. Guides explain the limits of general information and distinguish it from a particular application. No approval guarantees, automatic eligibility decisions, fixed agency prices, fabricated credentials or customer testimonials are included.

The user confirmed the audience is Iranian. Actual agency service availability by destination has not yet been supplied; destination listings are information guides, with service scope to be confirmed before ordering.

Public telephone, email, address and WhatsApp destination are taken from aradgasht.com. Ticket booking and payment remain on that website.

## Functionality

The destination finder displays related internal guides. The consultation form creates a preview in the browser, then lets the visitor open WhatsApp or copy the text. It does not send messages automatically, create a visa application or store form submissions in a database. There is no document upload or payment form. Hosting is static; photos and the font are local assets, with no third-party analytics scripts added.

The SVG brand mark is shared by the header, footer and favicon. Vazirmatn is distributed under the included SIL Open Font License.
