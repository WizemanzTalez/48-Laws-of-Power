# The 48 Laws of Power — Field Guide

A dark, editorial website inspired by Robert Greene's *The 48 Laws of Power*.
It presents all 48 laws as a browsable library, each with:

- **The Principle** — the idea in plain language.
- **The Precedent** — a story from history where the law played out.
- **The Modern Move** — a practical, ethical way to apply it today.

The look is built around the book's classic palette: ink black, parchment cream,
crimson red, and antique gold. Typography pairs Cormorant Garamond for display
serif text, Cinzel for inscriptions, and Manrope for interface text.

## Run the site

From this folder, start a small local server:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000> in your browser.

> You can also double-click `index.html`, but a local server is recommended so
> deep links like `http://localhost:8000/#law-13` work reliably.

The original terminal app is still here and untouched:

```bash
python3 main.py
```

## Project structure

```text
48-Laws/
├── index.html          # Page structure: header, hero, sections, dialog
├── css/
│   └── styles.css      # All styling, animations, and responsive rules
├── js/
│   ├── laws.js         # The 48 laws: title, theme, principle, story, move
│   └── app.js          # Rendering, search, filters, dialog, navigation
├── favicon.svg         # Gold "48" seal favicon
├── main.py             # Existing terminal version (not modified)
└── README.md
```

HTML, CSS, and JavaScript are kept in separate files. There are no frameworks
or build tools: open the files, edit, refresh, and see the change.

## Features

- **All 48 laws** in a responsive card grid.
- **Search** across titles, principles, historical examples, and modern moves.
- **Four currents** filter the library: Presence, Influence, Strategy, People.
- **Law dialog** with the full dossier, previous/next navigation, and arrow-key
  support (`←` / `→`).
- **Shareable deep links** such as `#law-24` and a "Copy link" button.
- **Draw a law** button for a random pick.
- **Mobile menu**, scroll progress bar, reveal-on-scroll animations, and a
  reduced-motion mode for visitors who prefer less movement.

## How the main pieces work

### 1. The data (`js/laws.js`)

Every law is one object in `window.LAWS`:

```js
{
  n: 1,
  title: "Never Outshine the Master",
  theme: "presence",
  essence: "One or two sentences shown on the card and in the dialog.",
  precedentTitle: "The Sun King's party",
  precedent: "The historical story.",
  practice: "The modern application."
}
```

To edit a summary or add a different example, change the text there. The number
of cards, theme counts, search, and dialog all update automatically because
they read from this single array.

### 2. The rendering (`js/app.js`)

- `lawCardTemplate()` turns one law object into the HTML for one card.
- `getVisibleLaws()` applies the current search text and theme filter.
- `renderLaws()` writes the filtered cards into `#law-grid` and updates the
  result count. The search box only rerenders the grid; it never reloads the page.
- `openLaw()` fills the `<dialog>` with the chosen law and opens it with
  `showModal()`, which gives us focus trapping, `Esc` to close, and a backdrop
  for free.
- `history.replaceState()` keeps the URL hash in sync without adding lots of
  extra entries to the browser history.

### 3. The styling (`css/styles.css`)

- **Custom properties** at the top hold the whole palette and font system. Change
  one variable (for example `--crimson`) to shift the theme everywhere.
- **CSS Grid** handles the hero, article layouts, theme cards, and the law grid.
- **Clamp()** keeps type and spacing fluid between phone and desktop sizes
  instead of hard-coding many font sizes.
- **Breakpoints** live at the bottom of the file. The main ones are 980px
  (hero and split layouts collapse), 900px (mobile navigation), 860px (dialog
  becomes a stacked sheet), 760px (theme cards stack), and 640px (single-column
  law cards).
- **Reveal animations** are opt-in via JavaScript: the page adds a `js` class to
  `<html>`, which lets the CSS hide `.reveal` elements until an
  `IntersectionObserver` marks them visible. If JavaScript fails, all content is
  still shown.

## Ideas for experimenting

1. **Change the mood**: edit `--gold`, `--crimson`, or the hero gradient and
   watch the whole site shift.
2. **Add a fifth theme**: add it to `THEMES` in `app.js`, give laws that theme in
   `laws.js`, and add a matching filter pill and theme card in `index.html`.
3. **Change the card treatment**: try a dark card variant by swapping the paper
   gradient in `.law-card` for an ink gradient and lightening the text variables.
4. **Reorder the laws**: the library displays `window.LAWS` in array order; sort
   a copy in `getVisibleLaws()` to explore other arrangements.

## A note on the content

This is an independent, unofficial field guide. The summaries and examples are
original interpretations written for educational purposes, and the "Modern Move"
sections deliberately steer the laws toward ethical, everyday use. Power without
ethics is just force — the goal here is to understand influence, not to exploit
people.
