# Learn and Build with Me

A personal static site for documenting a self-taught path through children's pattern drafting, grading, and construction. Markdown first; content starts rough and gets photos as each step is sewn.

## Commands

| Command | Action |
| --- | --- |
| `npm install` | Install dependencies |
| `npm run dev` | Local server at `localhost:4321` |
| `npm run build` | Write the static site to `./dist/` |
| `npm run preview` | Preview the production build |
| `npm run verify` | Typecheck, build, then run link/image/token/a11y/dependency audits |

Vercel runs `npm run verify` on every deploy. Pushing `main` deploys Production after that verify passes; treat a Ready Production deploy as shipped.

## Stats

Page views, referrers, and visitor countries are collected by Vercel Web Analytics. View them in the Vercel dashboard under the project's Analytics tab. Web Analytics must be enabled there once for collection to start.

To keep your own visits out of the numbers, open `/stats-opt-out/` on the live site once in each browser you use and press the button. The choice is stored in that browser, so repeat it after clearing site data.

## Content

- `src/content/foundations/` — measurements, bodice block, using the block
- `src/content/items/` — garments, starting with `baby-onesie/`
- `src/styles/tokens.css` — the only file for colors and fonts
