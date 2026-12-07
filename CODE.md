# Repères dans le code

Le code (pages et scripts) n'a pas de commentaires : tout ce qui est servi se
lit dans le code source, et le dépôt est public (règle du 5 décembre 2026, voir
`~/Developer/CLAUDE.md`). Les explications qui étaient en commentaires sont
ici, par fichier ; chacune est rattachée à la ligne de code qu'elle précédait
(entre accents graves). Les fichiers communs sont expliqués dans
`outils/communs/CODE.md`.

## `app.js`

- `const BOUNDS = "45.510,-73.600,45.545,-73.555";` : Plateau-Mont-Royal bounding box (south, west, north, east)
- `const OVERPASS_ENDPOINTS = [` : Main instance first, mirrors as fallback when it is overloaded
- `const FETCH_TIMEOUT = 40000;` : background request, Overpass can take 25 s+
- `const DATASETS = {` : Overpass is only queried in the background to update them. Keep the queries above in sync with scripts/update_osm_data.py.
- `const REFRESH_MIN_AGE = 60 * 60 * 1000;` : don't hit Overpass if local data is < 1 h old
- `function esc(s) {` : OSM tags are user-contributed: never inject them raw into innerHTML
- `setTimeout(() => (overlay.hidden = true), 500);` : in case transitionend never fires
- `async function loadLocal(ds) {` : Best local copy: whichever of the browser cache and the bundled snapshot is newer. Returns { t, data } or null.
- `const res = await fetch(ds.snapshot);` : same request as the <link rel="preload">
- `async function fetchOverpass(query) {` : Network only: tries each Overpass endpoint in turn, throws if all fail
- `async function refreshFromOSM(ds, local) {` : Background update. Returns fresh elements, or null when skipped / not better.
- `if (local && elements.length < local.data.length * 0.5) {` : Guard against truncated/partial responses wiping out good data
- `function fingerprint(elements) {` : Order-insensitive fingerprint. Coordinates are left out on purpose: snapshots are rounded, so comparing them gives false positives. A moved-only feature still reaches the user on the next visit, since the fresh data is cached either way.
- `const tags = e.geometry ? "" : JSON.stringify(e.tags || {});` : cycling snapshots drop tags
- `id: ${e.type}/${e.id},` : node and way ids can collide
- `if (!layer._bbox) layer._bbox = layer.getBounds();` : Cheap bounding-box rejection before per-vertex haversine
- `const PIN_COLORS = {` : Teardrop pins in the style of Avant / Après and carte-au: a CSS square rotated 45° with one sharp corner, gradient fill, white border and a white line glyph.
- `const iconCache = new Map();` : Icons are immutable, so build each (type, variant) once
- `function makeIcon(type, variant) {` : variant: "normal" | "selected" (bigger, pulsing ring) | "small" (no info) | "dot" (another is selected)
- `const anchorY = Math.round((size * 41) / 34);` : Rotated square: the tip sits ~41/34 of the size below the top edge
- `if (m._variant === variant) return;` : skip needless DOM rebuild
- `if (btn.classList.contains("busy")) return;` : request already in flight
- `const attente = window.Chargement && Chargement.creer({` : Attente (base commune vendor/chargement.js, scène ch-gps de chargement-scenes.css) : le point de position émet des ondes, les stationnements s'allument du plus proche au plus loin.
- `const desktopMQ = window.matchMedia("(min-width: 761px)");` : Panneaux flottants vs carte Même seuil que le CSS (MAP-DESIGN-SYSTEM.md) : panneau latéral à partir de 761 px
- `const popupPadTL = { x: 24, y: 24 };` : Popup auto-pan padding, mutated in place so every popup sees current values
- `function sidebarDocked() {` : Desktop: sidebar shown unless collapsed. Mobile: it is an overlay, never in the way once closed.
- `function visibleMapRect() {` : The part of the map not covered by the header and the sidebar. Computed from the target layout, not from mid-transition rects.
- `function visibleCenterFor(coords, zoom) {` : Map centre that puts `coords` in the middle of the visible area, not behind a panel
- `const items = filtered.map((p) => ({` : Distance computed once per parking, not on every sort comparison
- `list.innerHTML = items.map(({ p, dist }) => ` : Real <button>s (ACCESSIBILITE.md): only phrasing content inside, hence <span>s
- `if (!desktopMQ.matches) setSidebarOpenMobile(false);` : On a phone the sidebar covers the map: close it first, so the flight is visible
- `map.once("moveend", () => markers[p.id]?.openPopup());` : Open after the flight so auto-pan doesn't fight the animation
- `function setSidebarOpenMobile(open) {` : Panneau latéral (MAP-DESIGN-SYSTEM.md) Ouvert par défaut sur ordinateur, fermé sur téléphone.
- `if (e.key === "Tab" && isOpen()) {` : Keep Tab inside the dialog while it is open
- `let usingKeyboard = false;` : Focus des popups au clavier (ACCESSIBILITE.md)
- `let popupOpener = null;` : element to give focus back to when the popup closes
- `$("#parking-list").addEventListener("click", (e) => {` : One delegated listener instead of one per card
- `map.on("click", deselectParking);` : Base map: OpenFreeMap (OpenStreetMap data, Positron or Dark style), added by vendor/carte/ with its credit
- `map.on("popupopen", (e) => {` : Keyboard users land inside the popup, and go back where they were when it closes
- `cyclingLayer = L.geoJSON(toCyclingGeoJSON(elements), {` : Canvas renderer: hundreds of polylines restyle much faster than SVG nodes
- `function fitToParkings() {` : Frame all parkings inside the area left visible by the floating panels Clamped to neighbourhood zooms: on a phone, fitting everything into the small visible area would zoom out to the whole island and pile up the markers.
- `function showParkings(elements, t, { initial }) {` : (Re)build markers and list. Safe to call again when fresher data arrives: the active filter, selection and open popup are preserved.
- `markers[p.id] = L.marker(p.coords, { icon: getIcon(p.type), title: p.n` : Popup HTML is built lazily, only when a popup actually opens
- `render(activeFilter);` : adds the markers matching the active filter
- `const slowTimer = !local && setTimeout(() => setStatus("Le serveur Ope` : Nothing local at all: the user has to wait for Overpass
- `console.warn("Mise à jour OSM impossible, données stockées conservées ` : OSM unreachable: keep showing the stored data silently
- `const cyclingLocal = loadLocal(DATASETS.cycling)` : Local data shows immediately; Overpass refreshes run one after the other (parkings first) to stay within Overpass rate limits.

## `chargement-scenes.css`

- `.ch-places, .ch-gps { --ch-rgb: 79, 70, 229; --ch-clair: #a5b4fc; }` : Scènes d’attente de statio-plateau (base : vendor/chargement.css, modèle outils/communs/) ch-places : chargement des stationnements ; ch-gps : « Trier par distance ».

## `index.html`

- `<link rel="alternate" type="text/markdown" title="llms.txt" href="llms` : Machine-readable summary for AI assistants (llmstxt.org)
- `<script>window.goatcounter = {path: function(p) { return location.host` : Mesure d'audience anonyme, sans cookie (voir confidentialite.html)
- `<link rel="preload" href="fonts/inter-latin.woff2" as="font" type="fon` : Polices hébergées dans le dépôt
- `<link rel="preload" href="data/parkings.json" as="fetch" crossorigin /` : Bundled data snapshot: fetched in parallel with the scripts
- `<link rel="stylesheet" href="vendor/carte/maplibre-gl.css" />` : Leaflet is self-hosted so the map never depends on a third-party CDN
- `<div class="ch ch-dans ch-places" role="status" aria-live="polite">` : Attente : base commune vendor/chargement.css, scène chargement-scenes.css (ch-places)

## `style.css`

- `@font-face {` : Stationnement Plateau : système de design des cartes de Gabriel Fortin (~/Developer/MAP-DESIGN-SYSTEM.md), dialecte « gf- ».Couleur de marque : indigo, comme l appli. Le vert, le bleu et l appareil. Les valeurs sombres reprennent celles du « dashboard verre » (requetes-311/docs/glass.css). Polices hébergées dans le dépôt (aucun appel à Google Fonts)
- `--ink-500: #5b6b62;` : ≥ 4.5:1 sur --glass-strong
- `--sidebar-w: 340px;` : plus large que le standard (260 px) : fiches de stationnement
- `--surface-hover: rgba(255, 255, 255, 0.55);` : Surfaces secondaires (absentes du standard, nécessaires au mode sombre)
- `@media (prefers-color-scheme: dark) {` : Jetons : mode sombre (valeurs du dashboard verre)
- `:focus-visible {` : Accessibilité (ACCESSIBILITE.md)
- `#map-overlay {` : Fond OpenFreeMap (vendor/carte/) : déjà pâle (Positron) ou sombre (Dark), sans filtre
- `.gf-icon-btn {` : Bouton rond secondaire du bandeau (géolocalisation)
- `.gf-info-btn {` : Bouton « i » + modale (patron canonique)
- `.leaflet-bottom.leaflet-right { bottom: calc(52px + var(--safe-bottom)` : FAQ et fiche de l Inter attribution passe au-dessus du badge de crédits
- `.pin-marker { position: relative; animation: marker-pop .45s var(--eas` : Marqueurs en goutte (famille avant-apres / carte-au)
- `.markers-settled .pin-marker { animation: none; }` : pop au premier chargement seulement
- `.dot-marker .pin { border-radius: 50%; transform: none; border-width: ` : Quand un stationnement est sélectionné, les autres deviennent des pastilles
- `.gf-don-btn + .gf-info-btn { margin-left: -6px; }` : « i » à 8 px du bouton « Me supporter » (MAP-DESIGN-SYSTEM.md) : l'écart de la barre est de 14 px

## Repris tels quels

Commentaires qui décrivent une structure de données, schémas en texte et code mis en commentaire : retirés des fichiers publiés, repris ici mot pour mot.

`app.js`, avant `const DATASETS = {` :

```
Bundled snapshots (refreshed by scripts/update_osm_data.py) are shown instantly;
```

`chargement-scenes.css`, avant `.g-rues {` :

```
Stationnement :    Vue du ciel : rangées de cases, une voiture tourne, cherche et se gare ;
   les cases libres s                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    allument du plus proche au plus loin.
```

# Scripts, tests et automatisation

Ancien texte d'en-tête de chaque fichier, puis les repères rattachés à une fonction
ou à une ligne de code.

## `.github/workflows/update-osm-data.yml`

- `workflow_dispatch:` : manual "Run workflow" button
- `run: python scripts/update_osm_data.py || echo "::warning::Some datase` : A failed fetch keeps the previous snapshot; don't fail the job for it

## `robots.txt`

- `User-agent: *` : Stationnement Plateau — https://parking.gabfortin.com Tous les robots sont les bienvenus, y compris les assistants IA.
- `User-agent: GPTBot` : Explicitly welcome AI crawlers and answer engines

## `scripts/update_osm_data.py`

```text
Refresh the bundled OSM snapshots in data/ from the Overpass API.

The site shows these snapshots instantly, then tries Overpass in the
background. Run manually or via .github/workflows/update-osm-data.yml.

Keep the queries in sync with OVERPASS_QUERY / CYCLING_QUERY in app.js.
```

- `ENDPOINTS = [` : Public Overpass instances are frequently overloaded (timeouts, 502/504): try each one several times with backoff before giving up.
- `MIN_ELEMENTS = {"parkings": 20, "cycling": 20}` : Sanity floor: never overwrite a good snapshot with a suspiciously small one
- `slim()` : Drop fields the app never reads and round coordinates to ~10 cm.
