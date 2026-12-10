# Evidentia — website and user guide

The public site of **Evidentia** (management of PD&I for the Brazilian Lei do Bem), published with GitHub Pages at
<https://laribeirojr.github.io/evidentia-site/>, in Brazilian Portuguese only.

| Folder | What it holds |
|---|---|
| `site/` | The home page template (`index.html`), the partials, styles, script, fonts, logo and the PDF guide (`downloads/`) |
| `content/strings.toml` | The words of the home page, header, footer and guide pages |
| `content/guide/` | The user guide, one Markdown page per chapter in `pt/`, and `contents.json` (parts and order) |
| `site/assets/guide/pt/` | The screenshots of the guide, taken from the real program on the ILLUSTRATIVE example |
| `scripts/import_guide.py` | Imports the guide, its screenshots and the PDF from the Evidentia source at each version |
| `scripts/build_site.py` | Builds `_site/` and checks it (links, images and their sizes, no third-party resources, size budget) |

The guide pages, `contents.json` and the screenshots are **not edited here**: they come from the Evidentia repository
(`docs/guide/pt/guia-do-usuario.md`, the same text as the PDF).

    python -m pip install -r requirements.txt
    python scripts/import_guide.py ../evidentia ../evidentia/docs/materials/out/Evidentia-guia-do-usuario.pdf
    python scripts/build_site.py        # build and check; --serve shows it on http://localhost:8000/

GitHub Pages must be enabled once in the repository settings with "Source: GitHub Actions"; the workflow
`.github/workflows/pages.yml` then builds and publishes the site at every push to `main`.

The commercial contact is set in `site.toml` (`contact_url`); while it is empty the site says the channel is being
prepared.

Design: the RockFace Suite site template, adapted from [MDraft](https://bgeneto.github.io/MDraft/) (MIT,
`LICENSE-MDraft.txt`), in the visual identity of the LCCMat laboratory (UnB): near-black green, emerald and mint, hexagons, mono labels;
dark by default, with a light theme. Space Grotesk and JetBrains Mono under the SIL Open Font License (`site/assets/fonts/`). Every screenshot shows ILLUSTRATIVE data.
