# Interactive map: "Education: the key to success?"

An open-source web map (Leaflet 1.9.4) that goes with the A2 poster. It shows upper secondary completion (SDG 4.1.2), the youth NEET rate (SDG 8.6.1) and the two combined, for Africa, Asia and Europe, plus a worldwide scatter chart.

## Files
- `index.html`: the page (layout, styles and all the map code).
- `countries.js`: country shapes (GeoJSON from Natural Earth via world-atlas) with each country's data attached.
- `qr/`: QR codes linking to the published map (SVG for print, PNG in dark and white).
- `make_qr.py`: makes a new QR code if you host the map somewhere else.

## Open it
- On your computer: double-click `index.html` (needs internet for Leaflet and the fonts).
- Online now: https://claude.ai/artifact/RcEpTueeX5kHM3pcQ3uVHB (the QR code points here). It's private until you share it from its page: open the link, choose Share, and make it viewable by anyone with the link, or poster viewers won't be able to open it.

## Host it yourself for free (GitHub Pages)
1. Create a free GitHub account and a new public repository, e.g. `education-map`.
2. Upload `index.html` and `countries.js` (Add file → Upload files).
3. Settings → Pages → Branch: `main`, folder `/ (root)` → Save.
4. After a minute the map is live at `https://YOUR-NAME.github.io/education-map/`.
5. Make a QR code for that address: `python make_qr.py https://YOUR-NAME.github.io/education-map/`

## Features
- Region buttons (Africa, Asia, Europe) zoom the map; links like `index.html#asia` open a region directly.
- Three views: combined (bivariate), completion, NEET. The legend changes with each.
- Hover or tap a country: completion, NEET, and for Africa the youth population and estimated NEET count, with a one-line verdict.
- Region summary: median completion, median NEET and their correlation (r).
- Scatter of 157 countries; the selected country is highlighted.
- Central European countries (AT, CH, CZ, DE, HU, PL, SI, SK) have a darker outline in the Europe view.
- Works on phones, and in light and dark mode.

## Optional: add a background basemap
The page draws only the country shapes, so it works anywhere without map tiles. If you host it yourself and want a basemap, add this line after the line in `index.html` that creates the map (`const map = L.map(...)`):

    L.tileLayer('https://{s}.basemaps.cartocdn.com/light_nolabels/{z}/{x}/{y}{r}.png',{attribution:'© OpenStreetMap © CARTO'}).addTo(map);

## Data
UNESCO UIS modelled completion rates (via Our World in Data); ILO modelled NEET estimates (World Bank WDI); UN World Population Prospects 2024. All values for 2025. Classes match the poster: completion 10/20/30/45%, NEET 15/22/30/38%, bivariate breaks 16% and 31% (completion), 22% and 30.5% (NEET).

Projection note: Leaflet uses Web Mercator, which enlarges Europe relative to Africa. The printed poster uses equal-area projections.
