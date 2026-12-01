# Japan × India — Two Countries. Many Ways to Live.

An interactive cultural exhibition comparing everyday life in Japan and India, based on the "India and Japan — Lifestyle Comparison" presentation.

It comes in two editions:

| Edition | Path | Built for |
|---|---|---|
| Desktop / web | `index.html` | Laptops, desktops, tablets |
| Phone | `phone/index.html` | Phones: bottom tab bar, portrait hero, swipeable Japan/India panels, panels that slide up from the bottom |

Each edition links to the other.

## Features

- Nine chapters: Everyday Lifestyle, Home Life, Food Culture, Education & Work, Transportation, Social Etiquette, Festivals, Modern Life and a Comparison Dashboard
- A cultural quiz with 10 questions, explanations, a certificate screen and a best score that stays saved
- Search (press `/`), bookmarks, a Japan / India / Both filter and dark mode
- Presentation mode for classrooms: press `P`, then use the arrow keys to move between chapters
- A print-friendly comparison summary
- Bookmarks, theme, quiz score and reading position are kept in the browser's localStorage

The site is plain HTML, CSS and JavaScript. It needs no framework, no build step and no backend. Fonts load from Google Fonts.

## Project structure

```
index.html          Desktop edition (ready to serve)
phone/index.html    Phone edition (ready to serve)
assets/img/         Photos from the presentation, upscaled with Real-ESRGAN
src/                Source used to generate both editions
  style.css         Shared styles
  phone.css         Phone-edition overrides
  body.html         Page markup (shared)
  phone.html        Phone-only markup (tab bar and sheets)
  app.js            All interactivity and content data
  build.py          Builds both editions from the source
.nojekyll           Tells GitHub Pages to serve the files as they are
```

## Publish on GitHub Pages

1. Create a repository and push this folder to it:
   ```bash
   git init
   git add .
   git commit -m "Japan × India cultural exhibition"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repo-name>.git
   git push -u origin main
   ```
2. On GitHub, open **Settings → Pages**. Under **Source**, choose **Deploy from a branch**, then pick `main` and `/ (root)`.
3. After a minute the site is live at `https://<your-username>.github.io/<repo-name>/`, and the phone edition is at `…/<repo-name>/phone/`.

## Preview locally

```bash
python3 -m http.server 8000
# open http://localhost:8000 and http://localhost:8000/phone/
```

## Edit and rebuild

Change the files in `src/`, then run these commands from the repository root:

```bash
python3 src/build.py src index.html ext:assets/img/ desktop phone/
python3 src/build.py src phone/index.html ext:../assets/img/ phone ../
```

Content such as dishes, festivals, quiz questions and comparison categories lives in the data arrays at the top of `src/app.js`.

## Content note

Everything follows the source presentation. Lifestyles vary across regions, households, generations and individuals. The site uses only qualitative comparisons, with no invented statistics or rankings, and does not portray either country as better than the other.
