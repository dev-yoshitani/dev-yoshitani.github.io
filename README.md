# [dev-yoshitani.github.io](https://dev-yoshitani.github.io/)

A small, bilingual index of three projects. The illustrations, styles and fonts are served with the page. There are no third-party requests or tracking scripts.

- [About Leo](https://dev-yoshitani.github.io/leo-flight/about/?lang=en) — build a rocket and fly a satellite in a 3D browser game. [Play in Japanese](https://dev-yoshitani.github.io/leo-flight/) or [read the illustrated guide](https://dev-yoshitani.github.io/leo-flight/遊び方.html).
- [Gemini Video Analyzer](https://dev-yoshitani.github.io/gemini-video-analyzer/) — see which frames were selected from a sample lecture.
- [Agent Core](https://dev-yoshitani.github.io/agent-core/) — compare drafts for changes to numbers, citations and claims.


Open [site/index.html](site/index.html) directly to preview the site. Use `?lang=ja` or `?lang=en` to choose the language. The links work without JavaScript in Japanese.

Run `python -m unittest discover -s tests -v` with Python 3.11 or later. GitHub Actions checks the links and local assets before deploying only `site/` to GitHub Pages on pushes to `main`.

The bundled subsets of Archivo and Zen Kaku Gothic New are distributed under the [SIL Open Font License](site/fonts/OFL.txt). When changing the copy, check glyph coverage and refresh the [share image](site/preview.png).
