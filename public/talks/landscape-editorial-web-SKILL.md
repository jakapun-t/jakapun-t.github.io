---
name: landscape-editorial-web
description: Build or restyle responsive editorial websites with the landscape-led visual style of the Kyoto in One Day site. Use for public-facing destination guides, itineraries, event programmes, and content-led landing pages that call for a photographic hero, expressive serif typography, a botanical palette, compact ticket facts, and optional interactive content.
---

# Landscape Editorial Web

Use [Kyoto in One Day](https://kyoto-in-one-day.jakapun.chatgpt.site) as a visual example. Apply the design to the user's own subject, text, imagery, and workflows. This skill includes the design system and implementation instructions. It requires no files from the reference website.

## Build the page around the visitor's next action

1. Identify the page's audience and the first action visitors need to take. For an existing site, inspect its stack, routes, content, interactions, and accessibility before editing. Reuse its components where they fit.
2. Choose the content order. A practical default is floating navigation, photographic hero, essential facts, the main information section, then an optional route, checklist, or closing action. Use sections only when the content warrants them. For an event, adapt itinerary panels to programme sessions. For a venue or brand, use product or visit details and a clear action.
3. Write one strong page title, a short introduction, and one primary action. Add a secondary action only for a distinct useful destination. Put practical facts such as duration, location, capacity, or price near the hero if the user can act on them.
4. Implement in the existing framework. For a new standalone page with simple interactions, use semantic HTML, CSS, and a small JavaScript module. Preserve existing links, forms, and state when restyling. Follow the user's requested delivery method.

## Apply the visual system

| Role | Default | Application |
| --- | --- | --- |
| Canvas | `#fcfdf8` | Off-white sky and main reading surface |
| Ink | `#20271d` | Body copy |
| Muted ink | `#495647` | Captions and helpful secondary text |
| Forest | `#30451e` | Primary buttons, navigation and strong accents |
| Olive | `#435c24` | Secondary headline phrase, inline links and controls |
| Lime | `#d3e580` | Ticket cards and small areas of emphasis |
| Pale green | `#edf3d8` | Tinted callouts and soft panels |
| Border | `#dce3cf` | Card borders and fine dividers |
| Dark landscape base | `#273d42` | Optional closing or checklist band |

- Pair a strong serif display face with a humanist sans for body text and controls. For Thai, start with **Noto Serif Thai + Noto Sans Thai**, keep Thai marks clear, and verify the headline at narrow widths. For Latin text, an editorial serif such as Instrument Serif or Fraunces can pair with Instrument Sans. Set the document language and use local-system fallbacks.
- Use a centered reading shell near `70rem` and a narrower section introduction. Use fluid type, with a display headline around `clamp(3rem, 7.6vw, 7rem)` on roomy layouts and a content-tested size on narrow screens. Set body text around `1rem` or larger with comfortable line height. Use generous vertical spacing and gentle corner radii around `1–1.5rem`.
- Carry the botanical family across navigation, cards and forms. For a different brand, map its colors to the same visual roles and check contrast on both solid surfaces and images. Keep blur and shadow restrained.

## Build the signature composition

### Floating navigation and landscape hero

- Place a short, centered pill navigation over the hero. Use an opaque-enough off-white surface, a fine border, light blur, and a forest pill for the main action when space permits. Give links roomy hit areas and visible focus. Use compact labels, wrapping or a disclosure menu if the navigation cannot fit.
- Select one wide, rights-cleared landscape with quiet space above the horizon and a clear foreground or landmark. Prefer a picture with a meaningful focal point in both wide and narrow crops. Use responsive image sources where supported. Set the image below a pale top gradient so the centered copy reads clearly and the scene stays visible in the lower half.
- Use relative positioning and an isolated stacking context. Layer the landscape, gradient, optional glass accents, then copy. Keep decorative layers noninteractive and hidden from assistive technology. If a photo conveys information, render it as an image with alt text and add the required credit.
- For the Kyoto treatment, use a brief botanical-tinted word or phrase within the serif title. Leave space for the landscape beneath the actions. Optional soft cloud gradients and a few translucent squares near the outer edges add depth. Use one short entrance animation if helpful and disable it under reduced-motion preferences.

### Ticket facts and content panels

- Tuck up to three ticket cards into the transition between the hero and the body. Give each card one short label and a larger value. Pair pale lime variations with dark text. Add subtle side notches using masks or pseudo-elements, with plain rounded cards as the fallback. Start with about `3rem` of overlap on desktop and reduce it on narrow displays. Stack or wrap the cards when actual copy needs the space.
- Use pale editorial panels with quiet borders and strong serif titles. Group related information inside each panel and use inset callouts only for practical details.
- For a real sequence such as itinerary stages, use native `details` and `summary`. Let the active panel expand on desktop and reflow to a vertical list on tablets and phones. Start with a useful panel open. Use order markers only when they communicate sequence. Let keyboard and screen-reader users operate the same controls.

### Supporting sections

- For a route, put a simple labeled schematic or rights-cleared map on one side and an ordered list of stops with working directions on the other. Stack on phones. If the map is schematic, describe its level of precision in the caption and offer the route as text.
- For a genuine preparation checklist, use a pale translucent panel over a darkened landscape. Show a labeled progress bar and a text count. Use labeled native checkboxes. When persistence is appropriate, store only stable item IDs in `localStorage` under a page-specific key. Handle unavailable storage while keeping the checklist and progress usable.
- Close with a slim accent footer or a final action that matches the page's purpose. Credit photography near the image or in a clear credits area. Use the user's assets or obtain original or licensed alternatives for each project.

## Verify before delivery

- Review at approximately 360, 768 and 1440 CSS pixels, plus a narrower width or enlarged text when possible. Check for clipped titles, overlapping tickets, unintended horizontal scroll, and mobile crops that hide the subject.
- Check heading order, keyboard navigation, visible focus, anchor offsets below sticky navigation, contrast, reduced motion, and alt text. Prefer touch targets around 44 CSS pixels.
- Exercise the primary action and all links or forms you changed. For interactive itinerary and checklist patterns, verify expanded panels, count updates, reload persistence, and operation when storage is unavailable.
- Check that photos load at the intended crop and that any usable text and controls remain visible if fonts, blur, or decorative imagery fail to load. Remove placeholder copy and test the actual deliverable in its normal entry point.

## Example request

> Use $landscape-editorial-web to create a one-page guide for our sculpture garden. Use our own landscape photo, feature opening hours and accessibility near the top, and include a walking route with links to each entrance. Make it easy to use on phones.
