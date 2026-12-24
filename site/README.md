# PrepMeCalc website

A static site: one home page and one page per section, each with its own scroll-driven 3D scene.

```
cd site
npm ci
npm run dev      # build and serve on http://localhost:4173
npm run build    # build into site/dist
```

| Where | What |
|---|---|
| `src/rooms.js` | Colours and words for every section and scroll step |
| `src/scenes/` | One file per 3D scene. `update(s)` draws the scene at scroll step `s` |
| `src/stage.js` | Camera, light, shadows and shared building blocks |
| `src/pages.js` | HTML for every page, used by the build and in the browser |
| `src/main.js` | Scrolling, navigation, search, the pack, downloads |
| `data/demos.json` | What each program shows on screen, recorded by `python site/tools/demos.py` |

The program list comes from `../programs.json` and the files from `../programs`, so the site is up to date after a rebuild. ZIPs are made in the visitor's browser. After changing what a program displays, run `python site/tools/demos.py` again.

`.github/workflows/site.yml` publishes to GitHub Pages on every push to `main`. It needs **Settings > Pages > Source: GitHub Actions**, and does nothing until that is on.
