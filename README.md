# ChacotaMix site

Static site for ChacotaMix (GitHub Pages). pt-BR at `/`, English at `/en/`.

- Edit `build.py`, then run `python3 build.py`; it writes the HTML, CSS and JS files.
- `releases.json` holds the latest Mac and Windows releases. The Mac release script updates the Mac entry and the site reads it at runtime. Update the Windows entry only with the verified installer URL, SHA-256, version and date, then rebuild the site.
- Mac and Windows builds are published as GitHub Releases on this repo.

No cookies, no tracking, no external fonts or scripts.
