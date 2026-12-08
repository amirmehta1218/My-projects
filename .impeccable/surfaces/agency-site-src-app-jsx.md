---
version: 1
slug: "agency-site-src-app-jsx"
primary_target: "agency-site/src/App.jsx"
related_targets: ["agency-site/index.html"]
---

# Agency landing page

Scope: the public landing page for the website-and-visibility service (agency-site). Visitor mode: Persuade.

Audience: owners of small local businesses with a weak or missing web presence, meeting this page on a phone, usually from social media or a DM. Job: believe their business could look this good and get seen by more people, then get in touch. Action: send their business name and a way to reach them through the on-page form. Proof: none exists yet; the page's own craft is the sample, and every shop shown is labelled as a sample. Constraints: no invented clients, numbers, prices, or delivery-day counts; brand name is a placeholder constant.

Memorable moment: the visitor types their business name and it lights up as a neon sign over a dark shopfront.

Unresolved: brand name, contact method / form endpoint, pricing, delivery time.

## Direction contract

THESIS: Getting seen is a shop sign switching on at night. The page is one street after dark where businesses light up as you walk it. It refuses the category default of a glossy 3D object floating beside a headline and a row of service cards.

OWN-WORLD: Wet asphalt night, a deep blue-black ground (never pure black), sodium-amber streetlight, warm lit-window yellow, and a full sign palette of tube pink, tube teal and mint, each a named role that owns whole signs and windows. Neon lettering in a tube face (Tilt Neon), painted box signs in a signage face (Bungee), and reading text in a plain grotesk (Hanken Grotesk). Components are shop parts: buttons are lit door plaques, the form is a window card, and sections are shopfronts with awnings, shutters and reflections on the pavement.

STORY: The visitor understands that a dark shop gets passed by. They believe this team builds the site fast with AI and then gets it seen on social media, because they watch sample shops light up with their own site in the window and posts spreading. They type their business name, see it lit, and send it.

FIRST VIEWPORT: Full-height night street. In the centre is one dark shopfront with an unlit sign board above it; a streetlamp cone falls from the top left. The headline "Your business is open. Can anyone see it?" is set large in the left column on desktop, above the shop on mobile. The window card form (business name + phone or email + "Light it up") sits in the shop window. Typing the name renders it on the sign as neon, live. The primary action is the form's button.

FORM: Main Street at night, chosen by the user over the assigned poster-wall direction (my own top-ranked candidate, list position 1). seed:66b787e32e371cb7. Roll degraded: no challengers. Signature interaction: the typed name ignites on the sign. Motion grammar: things switch on (flicker then hold); scroll walks the street horizontally on desktop, with each sign igniting as it reaches centre; Lenis smooth scroll is driven by the GSAP ticker; reduced motion means every light is already on and nothing flickers.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
