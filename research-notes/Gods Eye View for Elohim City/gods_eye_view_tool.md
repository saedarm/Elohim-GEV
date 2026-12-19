# God's Eye View (bilawalsidhu/gods-eye-view): what it is, how it's built, and whether a hobbyist can aim it at a rural site

Method note: Primary evidence is the repo itself. I shallow-cloned github.com/bilawalsidhu/gods-eye-view (HEAD commit dated 2026-12-11) and read README.md, package.json, LICENSE, CHANGELOG.md, DATA_SOURCES.md, docs/DIRECTOR-DATA-PACKS.md, docs/KNOWN-ISSUES.md, src/data/geoFileImport.js, src/render/cesium/google3d.js (grep), src/render/cesium/effects.js, src/styles/thermal.js. Repo URLs below point to github.com paths in that repo. The GitHub API refused this session, so star counts come from a stored GitHub page copy and third-party sources.

## 1. What it is and what stack it's built on

### Takeaway
God's Eye View (GEV) is a browser-based live 3D globe. It is a Vue 3 + Pinia + CesiumJS app built with Vite, with a Node server/proxy that brokers keyed APIs. It uses Google Photorealistic 3D Tiles (direct or through Cesium ion) for the photoreal planet and the OpenAI Realtime API (or Gemini) for voice. deck.gl is not used: it does not appear in package.json.

### Cited Findings
- Tagline: "A spy-satellite simulator in your browser. Except the data is real." You can click any satellite, plane, ship or public camera and track it. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Stack, in the README's words: "**Vue 3** and **Pinia** for the interface, **CesiumJS** for the globe and **Vite** to build it — plus **Google Photorealistic 3D Tiles** for the planet and the **OpenAI Realtime API** for voice." — [README, Under the Hood](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- package.json (name `gods-eye-view`, version 0.4.0, license MIT, engines node >=24.14 <25 or >=26 <27). Runtime dependencies: `cesium ^1.124.0`, `vue ^3.5.44`, `pinia ^2.3.1`, `satellite.js ^6.0.2` (SGP4), `hls.js` (live camera video), `mapillary-js`, `h3-js`, `kdbush`, `geotiff`, `hyparquet`, `@mapbox/vector-tile`, `pbf`, `mgrs`, `egm96-universal`, `@meri-imperiumi/eccodes-wasm` (GRIB weather decoding), `@jtarrio/webrtlsdr` (SDR), `vue-i18n`. Dev dependencies include `vite`, `vite-plugin-cesium`, `@vitejs/plugin-vue`, `typescript`, `puppeteer`, `happy-dom`. **No deck.gl, no Mapbox GL, no three.js.** — [package.json](https://github.com/bilawalsidhu/gods-eye-view/blob/main/package.json)
- Google 3D loading in code: `src/render/cesium/google3d.js` calls `Cesium.createGooglePhotorealistic3DTileset(...)` and `Cesium.Cesium3DTileset.fromUrl(...)`. — [src/render/cesium/google3d.js](https://github.com/bilawalsidhu/gods-eye-view/blob/main/src/render/cesium/google3d.js)
- Source tree from the README: `main.js` (bootstrap: Google 3D tiles, layer registration), `ui/` (Vue views, Pinia stores), `hud.js`, `keySetup.js` (POWER UP panel), `mapStackController.js` (Google 3D / Esri / OSM / ion basemaps), `voice/` (OpenAI Realtime + voice tools), `layers/`, `data/` ("one module per layer"), `data/local_data/` (bundled datasets), `scenes/` (cinematic scene director). The repo root also has `server/`, `scripts/`, `public/`, `docs/`, `Dockerfile`, `compose.yaml`, and `pinokio/`. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md); repo root listing from clone
- Server side: "Every API that touches a private key (OpenAI, AISStream, OpenSky OAuth, camera frames) is brokered through a hardened server-side proxy with SSRF protection... The only keys the browser sees are Google Maps and Cesium ion." — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Install paths: one-click through Pinokio; a terminal (`npm ci`, `npm run dev`, localhost:4173); or Docker Compose. The server binds to localhost by default. — [README Quick Start](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md); [GitHub repo page](https://github.com/bilawalsidhu/gods-eye-view)
- It is also an MCP server, so Claude Desktop, Codex or ChatGPT desktop can open and drive the globe (docs/MCP_SETUP.md). — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Maintainers: Bilawal Sidhu and Sameh Khamis at Halfpixel. "God's Eye View™ is a trademark of Metaversity LLC, used under license by Halfpixel, Inc." A hosted version has a waitlist at godseyeview.ai/online. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)

### Inferences
- The renderer is plain CesiumJS, so standard Cesium APIs are available to anyone editing the source. The repo has a renderer abstraction (`src/render/`, `docs/RENDERER-CONTRACT.md`, test files like `noCesiumOutsideRender.test.mjs`), so contributors are expected to keep Cesium calls inside `src/render/`. That adds friction for quick hacks.

### Gaps
- I did not fetch godseyeview.ai itself. Its content here is known only through the README's links (download, guide, releases, press).

## 2. Data layers and their sources

### Takeaway
There are about two dozen live layers, mostly keyless public feeds: OpenSky/adsb.lol flights, CelesTrak satellites, AISStream ships, USGS quakes, NASA FIRMS fires, NOAA weather, city traffic cameras, GTFS-RT transit and rail, OSM-derived layers, GDELT news, and more. It also bundles static datasets: datacenters, dams and submarine cables.

### Cited Findings (all from the README layer table unless noted — [README, What's on the Globe](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md))
- Map stack: Esri World Imagery (keyless default), OSM fallback, Google Photorealistic 3D (via Cesium ion with a free key, or direct Google with a metered key), other ion-hosted stacks.
- Live flights: "11,000+ live aircraft + route history" from OpenSky + adsb.lol. Keyless, with an optional OpenSky key for more polling credits.
- Military flights: adsb.lol. GNSS integrity: adsb.lol with GPSJAM aggregation.
- Ships: "Live Vessels" from AISStream. Needs a free key.
- Satellites: "About 1,600 objects in seven classes (Stations, Imaging, Telecom, Starlink, Probes, Debris, Classified)" from CelesTrak. Classified objects come from amateur optical tracking (SeeSat-L). SGP4 propagation; TLEs are cached on disk.
- Earthquakes (USGS, last 24 h). Active fires (NASA FIRMS, free key). Fire perimeters (WFIGS/NIFC).
- Weather (keyless): wind from NOAA GFS / ECMWF IFS; rain radar (contiguous US only), GOES satellite clouds and lightning density from NOAA nowCOAST; cyclones from NHC/CPHC/JTWC. Air quality from OpenAQ and Open-Meteo.
- CCTV mesh: "up to 7,350 camera locations" from city/DOT APIs (Austin, TxDOT, Caltrans, TfL London, Ontario 511, Finland, DriveBC, Delaware live video, NSW, WSDOT, Oregon TripCheck, Japan MLIT and others). Some are opt-in, such as NYC, Florida FL511 and Houston TranStar, each with its own permission caveats. Camera "poses are estimated priors you calibrate by dragging a gizmo."
- Mapped ALPR cameras (OpenStreetMap incl. DeFlock; "Locations and tags only: no plate data, no video"). Mapped military installations (OSM, "incomplete by nature"). FAA prohibited and restricted airspace.
- Traffic: simulated vehicles on OSM roads. TomTom (free key) adds live flow speeds. "Individual vehicle positions are not live observations."
- Street level: Mapillary (free token), Google Street View (Google key, only on the Google 3D map), KartaView and Panoramax (keyless).
- Transit and rail: operator GTFS-Realtime feeds for many cities and countries (includes Cincinnati trams). Bikeshare from GBFS. Directions from OSRM on FOSSGIS servers. Radio from Radio Browser (up to 750 stations). Space launches from Launch Library 2. Wildlife from iNaturalist/Acartia. News from GDELT (keyless), World News API (free key), Liveuamap (paid).
- OSM Places voice search needs your own Overpass server (`OVERPASS_UPSTREAMS`). The README warns: "Older versions query public OpenStreetMap Overpass servers, which now refuse them."
- Bundled static infrastructure: "Datacenters (4,352), Dams (706), and Submarine Cables (712)." Bundled datasets keep their own terms; per a third-party summary, TeleGeography cables are CC BY-NC-SA. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md); [explainx.ai](https://explainx.ai/blog/gods-eye-view-open-source-spy-satellite-simulator-august-2026)
- Per-source licences and attribution are in DATA_SOURCES.md. For example, OpenSky is under a "Non-commercial research/education license" and adsb.lol under ODbL 1.0. — [DATA_SOURCES.md](https://github.com/bilawalsidhu/gods-eye-view/blob/main/DATA_SOURCES.md)

### Inferences
- In a rural US location, layers that depend on city feeds (CCTV, transit, rail, bikeshare, mapped ALPR) will likely be empty or sparse. Global layers (flights, satellites, weather, fires, quakes, wind) work anywhere. This follows from how the sources are scoped; I did not test it.

### Gaps
- I did not check how complete each feed is for any specific rural place.

## 3. API keys, accounts, and costs (as of Dec 2026)

### Takeaway
No key is needed to start: you get Esri imagery and keyless terrain in 2D plus most live layers. Photoreal 3D needs either a free Cesium ion Community token (personal/non-commercial, 1,000 Google root tiles/month) or a billing-enabled Google Maps key (1,000 free Photorealistic 3D events/month, then $6 per 1,000). Voice needs OpenAI (metered) or Gemini.

### Cited Findings
- "Local setup needs no account or API keys. The app opens with Esri satellite imagery and keyless terrain." Keys are added in-app through **POWER UP → Provider Settings**. They are written to the repo-root `.env` (or Pinokio's `pinokio/ENVIRONMENT`) or read from the macOS Keychain. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Basemap ladder: nothing gives Esri imagery and terrain "in 2D". A free Cesium ion token gives "Google Photorealistic 3D cities and world terrain — eligible personal, non-commercial use". A Google Maps key gives "The same 3D direct from Google, plus Google place search — the billing-enabled, metered route". — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- The README lists nine keys: Cesium ion (free), Google Maps (metered), OpenAI (metered), AISStream (free), NASA FIRMS (free), TomTom (free tier), Mapillary (free), World News API (free, 50 points/day), Liveuamap (paid). Optional extras: OpenSky (free, more credits) and Launch Library 2 (paid Patreon token). Env var names include `CESIUM_ION_TOKEN`, `GOOGLE_MAPS_API_KEY`, `GOOGLE_MAPS_SERVER_API_KEY`, `OPENAI_API_KEY`, `AISSTREAM_API_KEY`, `MAPILLARY_CLIENT_TOKEN`, `GEMINI_API_KEY`. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md); `.env.example` in the repo
- OpenAI voice has an in-app spend readout, a $2 warning, and a "$5 hard cap" for API-key sessions. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- The README's cost claim: "the first 1,000 Photorealistic 3D Tiles sessions each month are currently free, and one root request supports roughly three hours of rendering." It tells readers to check Google's pricing page. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Google pricing page (last updated 2026-12-10): Photorealistic 3D Tiles (Enterprise tier) has a free cap of 1,000 events/month. Per 1,000 events after that: $6.00 (0–100k), $5.10 (100k–500k), $4.20 (500k–1M), $3.30 (1M–5M), $2.40 (5M+). 2D Map Tiles: 100,000 free, then $0.60/1k. Street View Tiles: 100,000 free, then $2.00/1k. — [Google Maps Platform pricing](https://developers.google.com/maps/billing-and-pricing/pricing)
- Cesium ion Community (free) eligibility: "non-commercial personal projects, exploratory commercial or government development... and unfunded educational activities." A paid account is required if your company has over $50K in annual revenue or funding, or for government projects. Community quotas: 15 GB/month streaming, 10 GB storage, "Google Photorealistic 3D Tiles: 1,000 root tiles/month", 50,000 geocodes/month, individual account only. Paid tiers: Commercial $149/mo individual ($524 team), Premium $499/mo individual ($874 team). — [Cesium ion pricing](https://cesium.com/platform/cesium-ion/pricing/)
- EEA note: under Google's EEA terms (from 8 July 2025), "some Map Tiles API content will no longer be returned" to EEA billing addresses. — [Google 3D Tiles overview](https://developers.google.com/maps/documentation/tile/3d-tiles-overview?hl=en_in)

### Inferences
- A solo hobbyist in the US could likely run photoreal 3D for free, through either route, if usage stays near 1,000 sessions/root loads a month. This matches the README's claim. The Google route still requires a billing account, so set a budget alert.

### Gaps
- Unverified: that one root request covers about 3 hours of rendering. This is the README's claim; the Google pricing and overview pages I fetched do not state the session length.

## 4. Licences and terms: the repo and Google 3D Tiles

### Takeaway
The code is MIT-licensed (Copyright 2026 Bilawal Sidhu). Data and models have their own terms. Google's 3D Tiles policies require on-screen attribution, forbid prefetching, caching and offline use, and forbid extracting 3D objects or building 3D models from the tiles. The name "God's Eye View" is trademarked.

### Cited Findings
- LICENSE: "MIT License / Copyright (c) 2026 Bilawal Sidhu". — [LICENSE](https://github.com/bilawalsidhu/gods-eye-view/blob/main/LICENSE)
- "Released under the MIT License. Bundled and live datasets carry their own terms — see DATA_SOURCES.md." Bundled 3D models are the project's own procedural models (MIT), except `iss.glb`, which is NASA public domain. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md); [DATA_SOURCES.md](https://github.com/bilawalsidhu/gods-eye-view/blob/main/DATA_SOURCES.md)
- The repo's own Google guidance: "Google Maps Content (tiles, geocodes, places) **may not be cached, stored, rehosted, or committed** — this app only ever uses it live". The "Google" attribution must stay visible on the globe. The README's promotional clips that show Google 3D tiles "aren't licensed for standalone reuse." — [DATA_SOURCES.md](https://github.com/bilawalsidhu/gods-eye-view/blob/main/DATA_SOURCES.md); [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Google Map Tiles API policies:
  - Apps must "aggregate, sort, and display in a line, all attributions for displayed tiles".
  - Don't modify or obscure the Google logo.
  - CesiumJS apps must enable `showCreditsOnScreen`.
  - You "must not pre-fetch, index, store, or cache any Content except under the limited conditions stated in the terms". Offline uses are prohibited.
  - Overlays are allowed only if "3D objects aren't extracted, traced, or otherwise derived by hand or machine from Photorealistic 3D Tiles".
  - Don't use Maps content to "build 3D or terrain models".
  - In hybrid scenes, you must state which part comes from Google.
  — [Google Map Tiles API policies](https://developers.google.com/maps/documentation/tile/policies)
- Google Street View is shown only on the Google 3D map: "Google's terms keep Street View off other maps." — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Project policy: it "does not build features for named-person search, face recognition, or tracking individuals, and pull requests that cross that line won't be merged." — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)

### Inferences
- Adding your own glTF models or GeoJSON annotations on top of Google tiles is allowed, as long as you don't trace or derive geometry from the tiles. Taking screenshots or video for publication is a separate question that the fetched pages don't settle.

### Gaps
- I did not fetch Google's rules on screenshots and video of 3D tiles for publication, so that remains unverified.

## 5. Can a user fly to any coordinates, add pins and labels, load custom models or overlays, or tell a story over time?

### Takeaway
Built in:
- Fly to any coordinates (decimal lat/lon or a `geo:` URI, no geocoder needed).
- Draw pins, lines and areas with names and colours, or have the voice agent draw them.
- Import GeoJSON, KML, KMZ and GPX files.
- Build Director scenes: camera shots with timing, plus "data packs" (GeoJSON, a PNG image draped at a height, or MP4/WebM/audio media markers).
- Use a world timeline to scrub weather and flights back in time.

Not built in:
- Loading your own glTF/GLB models or your own 3D Tiles tilesets through the UI.
- KML `<Model>` elements, `TimeSpan`/`TimeStamp`, Tours, NetworkLinks and descriptions. The importer strips all of these.

Adding custom models would mean editing source. That is technically simple because CesiumJS is underneath, but the codebase is large and strictly layered.

### Cited Findings
- Search: "Type decimal coordinates, a two-dimensional WGS84 `geo:` URI (for example, `geo:39.7392,-104.9903`), or a bundled city or landmark to fly there with no geocoder request". Other names go to Google if configured, then Photon and Nominatim. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Draw tool: "TOOLS ▸ Draw: pick Area, Line or Pin and a colour, click the vertices on the real world, double-click to finish, then name, recolour, hide or fly to each shape from its row." Voice can also outline real boundaries, measure distances, and draw routes. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Import (Tools panel): `GEO_FILE_ACCEPT = '.geojson,.json,.kml,.kmz,.gpx'`. Limits: 50 MB per file, 12 files at once, 250,000 vertices per file. The KML importer removes `NetworkLink`, `ScreenOverlay`, `PhotoOverlay`, `Model`, `Tour`, `description`, `ExtendedData`, `TimeSpan`, `TimeStamp`, `LookAt`, `Camera` and others. Imports are "session-local." — [src/data/geoFileImport.js](https://github.com/bilawalsidhu/gods-eye-view/blob/main/src/data/geoFileImport.js)
- Director data packs (scene document v5): formats are `geojson` (Point/LineString/Polygon, max 2,000 features and 50,000 positions), `image` (PNG up to 4096×4096 placed as a horizontal rectangle at a given height), and `media` (MP4/WebM or audio, attached to an anchor marker, never autoplays). Limits: 8 packs per scene, 8 MiB per asset. Assets go in `public/scene-assets/...`. "Transforms, terrain-relative placement, terrain collision avoidance, arbitrary GeoJSON styles and archive extraction are not implemented." Missing height means zero ellipsoid height, "which can be underground." — [docs/DIRECTOR-DATA-PACKS.md](https://github.com/bilawalsidhu/gods-eye-view/blob/main/docs/DIRECTOR-DATA-PACKS.md)
- Scene director: "Capture cinematic camera tours for clips and demos". Shareable scenes can be imported or shared as files or bundles "with camera anchors, authored moves and data packs". The bundled example is the Nepal Bhote Koshi flood replay (flood path, witness sources, before/after imagery). — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Time: voice commands like "Show me yesterday at 6 pm" → "Play it at hour speed" → "Go back to live". Observed weather sits on "one history timeline". The 0.4.0 release (2026-12-03) is titled "Ask the Globe, Ride a Satellite, Tell a Story." — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md); [CHANGELOG.md](https://github.com/bilawalsidhu/gods-eye-view/blob/main/CHANGELOG.md)
- Share links serialize camera, style, layers and one tracked target into a URL. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- glTF in code: the app loads its own fleet with `Cesium.Model.fromGltfAsync` (`src/render/cesium/drawModels.js`). Models are mapped by type in JSON catalogs such as `src/data/aircraftViews.json` (e.g. `"model": "aircraft/c172.glb"`) and `src/data/vesselViews.json`, with files under `public/models/`. 125 procedural models ship; contacts within 3 km of the camera switch from glyph to 3D model. — repo source; [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Extensibility as the README describes it: "Each layer is a separate module." New street-level providers implement a contract in `src/layers/streetLevel/registry.js`. "Missing a layer you want? Open an issue — or add it and send the PR." — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)

### Inferences
- Adding a static custom glTF, such as a building model at a fixed lat/lon, is low difficulty in raw CesiumJS: a few lines with `Model.fromGltfAsync` and a `modelMatrix`, or an entity with a `model` graphic. In this repo it means working inside `src/render/cesium/`, where tests enforce boundaries (e.g. `noCesiumOutsideRender.test.mjs`, an allow-list for Cesium usage). So it is moderate effort to do "properly", and easy as a local hack.
- Adding your own 3D Tiles tileset (for example, a drone photogrammetry model uploaded to Cesium ion) is the same kind of change. `google3d.js` already uses `Cesium3DTileset.fromUrl`. I found no user-facing setting for it, though I only did a partial grep.
- Time-stamped KML/GeoJSON storytelling, where features appear by date, is not supported by import because time elements are stripped. You would need to approximate it with Director shots that switch data packs per shot.
- Pins in the Draw tool and in data packs default to ground or ellipsoid height. Over Google 3D tiles in hilly terrain, check placement visually.

### Gaps
- I did not confirm whether drawn shapes persist across browser sessions. Imports are explicitly session-local.
- I did not check the full Director UI by running the app. Its capabilities here come from docs and README only.
- I did not do an exhaustive search for an existing "custom tileset/model" setting. My grep of `baseTilesets.js` and `mapStackController.js` for custom tileset or ion asset terms found nothing.

## 6. Visual modes (night vision, FLIR, CRT) and how they work

### Takeaway
The visual modes are GLSL post-processing shaders run as CesiumJS `PostProcessStage`s over the whole rendered globe. Number keys 1–6 switch between them. They are screen-space stylization of the normal colour image, not real thermal data.

### Cited Findings
- "Reskin reality: GLSL sensor looks over the normal globe — CRT, NVG, FLIR/thermal, Noir." Keyboard: "`1`–`6` visual styles · `H` HUD · `D` detection." There is a detection overlay of "screen-space bounding boxes and IDs on everything in view" and a military-style HUD. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Style modules live in `src/styles/`: `thermal.js`, `noir.js`, `retro.js`, `surveillance.js`, `anime.js`, `sensorWarp.js`, `styleStages.js`. `src/render/cesium/effects.js` builds Cesium post-process stages from each style's GLSL (`createStage({ name, fragmentShader: record.glsl, uniforms })`) and adds a sharpen pass and bloom. — repo source ([src/render/cesium/effects.js](https://github.com/bilawalsidhu/gods-eye-view/blob/main/src/render/cesium/effects.js))
- The FLIR shader header describes White-Hot/Black-Hot modes, "rising thermal haze, hot-spot bloom, temperature banding, soft IR diffraction". Uniforms are `sensitivity`, `bloom`, `mode`, `pixelation`, and `palette` ("1 = Ironbow 'Predator' color ramp"). The bloom is a separable 9×9 Gaussian. — [src/styles/thermal.js](https://github.com/bilawalsidhu/gods-eye-view/blob/main/src/styles/thermal.js)

### Inferences
- Because the "thermal" look is derived from rendered colour and luminance, it shows nothing about real heat. It is cosmetic.

### Gaps
- I did not read the NVG or CRT shader internals in detail. The NVG code is referenced in `src/ui/visualPresets.js` and `src/cockpitVisionPolicy.js`.

## 7. Dates, activity, stars, and known limitations

### Takeaway
- The project began as "WorldView" demos. Its changelog goes back to v0.1.0 dated 2026-02-09.
- It was open-sourced around 24 Aug 2026 and hit #1 on GitHub Trending.
- A stored copy of the GitHub page from early December 2026 shows about 68.4k stars, 13.6k forks, about 7,170 commits, and 124 open issues.
- It is very actively maintained: latest release v0.4.0 on 2026-12-03, and the HEAD commit is dated 2026-12-11.
- Self-described limits: it is not production-hardened; some layers are simulated or estimated (traffic, camera poses, launch trajectories); data lags by about one feed interval; and the code is MIT but the data is not.

### Cited Findings
- Former name: the project behind the series is "(formerly WorldView)". The series claims "25M+ views on YouTube". — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Open-source date: "August 24, 2026, per a GitHub commit titled 'Release God's Eye View as open source.'" On 28 Aug 2026 the repo had 8,258 stars, 1,843 forks and 54 open issues. — [explainx.ai (third-party)](https://explainx.ai/blog/gods-eye-view-open-source-spy-satellite-simulator-august-2026)
- Mid-Sept 2026: a roundup reported +14,777 stars in a week and 36k total (single source; the headline says "reportedly"). — [Digg / @thehypedotnews, 17 Sep 2026](https://digg.com/ai/b5uhslap)
- Early Dec 2026 (GitHub page stored copy retrieved 2026-12-07): about 68.4k stars, 13.6k forks, 1.2k watchers, 124 open issues, 337 PRs, 7,170 commits. — [GitHub repo page](https://github.com/bilawalsidhu/gods-eye-view)
- Version numbering conflict: CHANGELOG.md has `[0.1.0] — 2026-02-09`, `[0.6.0] — 2026-02-10`, `[0.7.0] — 2026-02-18`. After that it has "Unreleased" blocks (June to Aug 2026) and then `[0.4.0] — 2026-12-03`, which matches package.json 0.4.0. So version numbers appear to have been reset at or after the open-source release. I could not confirm this. — [CHANGELOG.md](https://github.com/bilawalsidhu/gods-eye-view/blob/main/CHANGELOG.md)
- Recognition: "#1 on GitHub Trending, daily and weekly", #8 Product of the Day on Product Hunt, and coverage by Al Jazeera, NDTV, Digg and others. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Self-described limitations:
  - "An evolving open-source client for exploration and learning — a fast, hackable foundation, not a hardened production service."
  - "Traffic is simulated along real roads... CCTV camera poses and rocket launch trajectories are coarse estimates."
  - The globe "renders as far behind real time as the feed is late."
  - Terrestrial AIS "goes quiet mid-ocean."
  - Not for navigation, emergency response or other safety-critical use.
  — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- KNOWN-ISSUES.md (updated 5 Nov 2026) lists the iNaturalist grid schema dependence and slow or uneven street traffic in dense city blocks. — [docs/KNOWN-ISSUES.md](https://github.com/bilawalsidhu/gods-eye-view/blob/main/docs/KNOWN-ISSUES.md)
- Sharing warning: a LAN-visible server "brokers your configured API keys to anyone who can reach it." Pinokio LAN and Cloudflare sharing are disabled. — [README](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)
- Early issues included Windows CRLF test failures, install errors, and a request for a lighter mobile profile. — [explainx.ai](https://explainx.ai/blog/gods-eye-view-open-source-spy-satellite-simulator-august-2026)

### Inferences
- Hobbyist feasibility for an arbitrary rural site, based on the findings above: it is feasible with no code changes to fly there, view it (Esri 2D for free, or Google 3D with a free ion token or a free-tier Google key), drop pins, lines and areas, import KML/GeoJSON/GPX, and record a Director camera tour with GeoJSON, image and media packs. Custom glTF buildings, custom 3D Tiles, or time-filtered features need source edits. That requires Node 24+ and comfort with a large, heavily tested Vue/Cesium codebase.

### Gaps
- Rural Google 3D coverage: Google's 3D Tiles overview page gives no coverage numbers and only points to a coverage page, which I did not fetch. I could not verify whether a given rural area has photoreal mesh or only coarser terrain and imagery. This needs a visual check at the target coordinates.
- I could not get the exact repo creation date from the GitHub API (access refused).
- I did not find or read any article or post by Bilawal Sidhu himself beyond the README text.
