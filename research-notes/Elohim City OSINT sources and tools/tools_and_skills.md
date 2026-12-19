# OSINT tools, methods, and AI-assistant capabilities for the Elohim City 3D visualization + Medium essay

Scope: a lean toolkit for a writer-developer building a historical 3D model of Elohim City (OK compound) in CesiumJS / God's Eye View + Blender, using free USGS data, and writing a Medium essay. Research date: Dec 2026. Constraint: nothing aimed at tracking or identifying living private individuals.

## Geospatial: georeferencing old aerials/topos, LiDAR, Cesium features, swipe comparison

### Takeaway
QGIS Georeferencer (free) is the right tool to pin 1990s aerial frames and old topo maps to real coordinates; PDAL can pull USGS 3DEP LiDAR straight from a public AWS bucket; CesiumJS already has the two features a "then vs. now" scene needs (clipping polygons to cut out modern 3D tiles, and per-layer split-screen imagery). Cesium also now ships official Claude Code skills, and a QGIS MCP server exists on GitHub.

### Cited Findings
**QGIS georeferencing of historic aerials**
- For non-orthorectified historic aerials, Vermont's state GIS office recommends a second-order polynomial transformation, which needs good control-point coverage; where terrain prevents that, use first-order (shift/scale/rotate only). Compare several transformations — [VCGI on Medium](https://medium.com/vcgi/georeferencing-vermonts-historic-aerial-imagery-2e52c0301b85)
- Place control points at corners, edges, and center, evenly spread. Best points are road intersections, building corners, landmarks; worst are forests, fields, water (land cover changes over time) — [VCGI](https://medium.com/vcgi/georeferencing-vermonts-historic-aerial-imagery-2e52c0301b85)
- Pitfalls: a second-order transform with poor point spread can distort the image until it's unusable; RMS error is less diagnostic for these images, so check visually; setting NoData=0 to hide the black collar also hides real pixels of value 0 (worse in 8-bit images); crop frame borders before georeferencing. Output is GeoTIFF — [VCGI](https://medium.com/vcgi/georeferencing-vermonts-historic-aerial-imagery-2e52c0301b85)
- Other step-by-step QGIS georeferencing tutorials: [Harvard mapping tutorial](https://mapping.share.library.harvard.edu/tutorials/qgis-hub/georeference/), [UMass workshop](https://umass-gis.github.io/workshops/content/georeferencing/tutorial.html); a QGIS plugin named "Historical Image Georeferencer" is listed in the plugin repo — [plugins.qgis.org](https://plugins.qgis.org/plugins/historical_image_georeferencer/) (not reviewed)

**LiDAR (USGS 3DEP) with PDAL**
- USGS 3DEP LiDAR is published as an AWS Public Dataset in Entwine Point Tiles (EPT), a streamable lossless format: over 10 trillion points in 950+ resources; EPT bucket `s3://usgs-lidar-public`; full-density LAZ in requester-pays `s3://usgs-lidar`; browser preview at usgs.entwine.io (Potree/Plasio) — [hobuinc/usgs-lidar](https://github.com/hobuinc/usgs-lidar)
- Read it with PDAL's `readers.ept` to clip an area for local use; EPT data is in EPSG:3857 and can be reprojected on the fly with PDAL's reprojection filter — [hobuinc/usgs-lidar](https://github.com/hobuinc/usgs-lidar)
- PDAL has an official tutorial for reading an EPT (Iowa) resource — [PDAL docs source](https://github.com/PDAL/PDAL/blob/03cb83a3bd91349fa00509b555f1d00110b7e262/doc/tutorial/iowa-entwine.rst); USGS has a training video on using a PDAL pipeline to create derivative elevation products — [USGS](https://www.usgs.gov/ngp-user-engagement-office/news/new-training-video-using-pdal-pipeline-and-arcgis-pro-create)

**CesiumJS features for "then vs. now"**
- `ClippingPolygonCollection` hides regions of a 3D tileset or terrain; it works on Google Photorealistic 3D Tiles; `inverse = true` shows only the inside of the polygon. Requires CesiumJS 1.117+. Example: `globalTileset.clippingPolygons = new Cesium.ClippingPolygonCollection({ polygons: [new Cesium.ClippingPolygon({ positions })] });` — [Cesium clipping polygons tutorial](https://cesium.com/learn/cesiumjs-learn/cesiumjs-clipping-polygons/); [Cesium blog, May 2024](https://cesium.com/blog/2024/05/02/new-cesiumjs-tutorial-hide-regions-of-3d-tiles-or-terrain-with-clipping-polygons/)
- `ImageryLayer.splitDirection` (default `SplitDirection.NONE`) assigns a layer to one side of a split view — [CesiumJS ImageryLayer reference](https://cesium.com/learn/cesiumjs/ref-doc/ImageryLayer.html). (The ref page did not document `scene.splitPosition`; I did not confirm the slider wiring from a primary page.)
- Cesium Stories: Cesium's no-code tool for 3D presentations (slides with rich text/images, time-dynamic data, measurement, styling, uploads of imagery/terrain/point clouds/3D models); stories can be shared by link and embedded in websites. Product page shows no deprecation or beta notice; it says you can start with a free account but gives no tier limits — [cesium.com/cesium-stories](https://cesium.com/cesium-stories); tutorial — [Stories intro](https://cesium.com/learn/ion/stories-introduction/); annotations added per [Cesium community post](https://community.cesium.com/t/new-annotations-for-cesium-stories/37427)
- Cesium blog in Dec 2026 is active (e.g., "Cesium Releases in December 2026," Dec 4, 2026) — [Cesium blog](https://cesium.com/blog/)

**Side-by-side swipe (2D)**
- `@maplibre/maplibre-gl-compare` is the MapLibre swipe plugin (v0.5.0 on npm) — [npm](https://npmjs.com/package/@maplibre/maplibre-gl-compare)
- Knight Lab's JuxtaposeJS (before/after image slider) is embeddable on Medium — [Knight Lab 2016](https://knightlab.northwestern.edu/2016/06/15/knight-lab-tools-now-embeddable-on-medium/index.html)

### Inferences
- The strongest "then vs. now" device for the essay: a georeferenced 1990s aerial frame on one side of a Cesium split view and modern imagery on the other, with Google 3D tiles clipped out over the compound footprint so a Blender-built period reconstruction can sit there instead.
- For Medium itself, a JuxtaposeJS slider of the same two images is the only interactive before/after that will embed (see storytelling section); the Cesium scene should live on a standalone page linked from the essay.
- LiDAR adds bare-earth terrain detail only; it won't show 1990s structures (3DEP collections are recent), so building footprints must come from historical aerials.

### Gaps
- Did not verify current USGS EarthExplorer access steps for NAPP/NHAP/Aerial Single Frame products for the Muldrow/Sequoyah County, OK area, or which years exist for that site. (Bellingcat's toolkit lists EarthExplorer as the USGS historical satellite/aerial archive — [toolkit](https://bellingcat.gitbook.io/toolkit/more/all-tools/earth-explorer.md).)
- Whether 3DEP coverage exists for the compound's exact area was not checked.
- Cesium ion free (Community) tier limits as of Dec 2026 not confirmed.
- Did not find a primary Cesium page confirming the `scene.splitPosition` slider pattern (it exists in Sandcastle examples historically, but unverified here).

## Storytelling / timeline tools and what Medium can embed

### Takeaway
Medium only embeds by pasting a URL handled through Embed.ly; no scripts, no raw iframes. That rules out Scrollama or a CesiumJS scene inside the post. Knight Lab's TimelineJS, StoryMapJS, and JuxtaposeJS are Medium-embeddable, and TimelineJS got a 2026 rewrite (TimelineNG). Flourish and Datawrapper also have oEmbed/Medium paths.

### Cited Findings
- Medium: "Embedding with the embed code is not supported... all you need is the URL." Embeds go through Embed.ly ("over 300 supported embed providers"); unsupported links become a preview card. "Medium does not allow users to insert and run scripts" — [Medium Help Center](https://help.medium.com/hc/en-us/articles/214981378)
- TimelineJS, StoryMapJS, and JuxtaposeJS embed in Medium via Embedly; embeds look static in the editor and become interactive when published — [Knight Lab 2016](https://knightlab.northwestern.edu/2016/06/15/knight-lab-tools-now-embeddable-on-medium/index.html)
- Aug 13, 2026: Knight Lab released TimelineNG at timeline.knightlab.com/ng/. Existing timeline configs work unchanged; new authoring UI resembles StoryMapJS's; media uploads need a (free, "as of today") Atmosphere account, otherwise export CSV/JSON or publish via Google Sheets; added proper share cards. Self-hosting guide available. The post does not say the old TimelineJS is retired — [Knight Lab, "TimelineJS Reimagined"](https://knightlab.northwestern.edu/2026/08/13/timelinejs-reimagined/)
- StoryMapJS: no 2026 changes described; a 2023 Knight Lab post flagged a basemap change affecting storymaps — [same post sidebar](https://knightlab.northwestern.edu/2026/08/13/timelinejs-reimagined/)
- Flourish supports oEmbed (JSON only) for visualizations and stories — [Flourish developers](https://developers.flourish.studio/embedding/oembed-integration); Embed.ly lists Flourish as a provider — [embed.ly/provider/flourish](https://embed.ly/provider/flourish)
- Datawrapper has a Medium integration — [Datawrapper blog](https://datawrapper.de/blog/medium-integrates-with-datawrapper) (not opened)

### Inferences
- Lean Medium stack: TimelineJS/TimelineNG (1992-2005 chronology: Elohim City founding, Millar, Strassmeir, OKC bombing, ATF informant Carol Howe), JuxtaposeJS (aerial then/now), and either a YouTube/Vimeo flythrough rendered from Cesium/Blender (video URLs embed natively via Embed.ly) or a link-out to a standalone Cesium page.
- Scrollama-style scrollytelling only works on a self-hosted companion page (GitHub Pages / Claude artifact), not inside Medium.

### Gaps
- ArcGIS StoryMaps free/public-account tier status in 2026 not checked.
- Did not verify that TimelineNG URLs (vs. classic TimelineJS URLs) still embed on Medium through Embed.ly.
- Flourish free-plan terms and Medium behavior not confirmed from a Medium source.
- Scrollama status not checked.

## OSINT methods: Bellingcat toolkit, archives, reverse image search, documents, OCR

### Takeaway
Bellingcat's Online Investigation Toolkit (bellingcat.gitbook.io/toolkit) is the current, maintained index and covers everything this project needs: EarthExplorer for historical aerials, SunCalc/ShadowMap for verifying photo dates and angles, Wayback/archive.today for 1990s-2000s web pages, Google Lens/TinEye/RootAbout for period photos, and Pinpoint/Zotero for document management. OCRmyPDF (Tesseract-based) handles scanned FOIA PDFs locally.

### Cited Findings
- Toolkit lives at bellingcat.gitbook.io/toolkit, source on GitHub at bellingcat/toolkit; structured into Categories, Resources (incl. an online safety page), and an All Tools list — [Bellingcat toolkit llms.txt](https://bellingcat.gitbook.io/toolkit/llms.txt); [GitHub](https://github.com/bellingcat/toolkit)
- Satellite/aerial: EarthExplorer (USGS historical archive), Copernicus Browser, NASA Worldview, OpenAerialMap; historical: Google Earth Pro (historical imagery), Google Maps historical Street View, Wikimapia — [toolkit](https://bellingcat.gitbook.io/toolkit/llms.txt)
- Geolocation/verification: SunCalc and ShadowMap (sun position/shadows), Overpass Turbo (OSM queries), GeoHints — [toolkit](https://bellingcat.gitbook.io/toolkit/llms.txt)
- Archiving: Wayback Machine, archive.today, Web Archives browser extension, Hunchly, Bellingcat Auto Archiver — [toolkit archiving](https://bellingcat.gitbook.io/toolkit/categories/archiving.md)
- Reverse image search: Google Lens, TinEye, Search by Image extension, RootAbout (searches Internet Archive images) — [toolkit](https://bellingcat.gitbook.io/toolkit/categories/image-video/reverse-image-search.md)
- Documents: Google Pinpoint (indexes uploads with text recognition/transcription), Zotero (collect/annotate/cite), Uwazi, OCCRP Aleph — [toolkit](https://bellingcat.gitbook.io/toolkit/llms.txt). Toolkit has no dedicated OCR category.
- OCRmyPDF adds an OCR text layer to scanned PDFs so they're searchable (Tesseract under the hood) — [PyPI](https://pypi.org/project/ocrmypdf/); [README](https://cdn.jsdelivr.net/gh/ocrmypdf/OCRmyPDF@main/README.md)
- DocumentCloud (run by MuckRock) offers document upload/annotation, OCR (advanced OCR add-ons released 2023, OCR release notes Mar 2025), and an API — [MuckRock release notes 2023](https://www.muckrock.com/news/archives/2023/sep/25/release-notes-new-ocr-add-ons-muckrock-features-and-python-wrapper-improvements/); [2025 notes](https://muckrock.com/news/archives/2025/mar/25/release-notes-documentcloud-ocr); [API](https://next.www.documentcloud.org/help/api)

### Inferences
- Concrete sources to run through these tools: archived 1990s-2000s pages about Elohim City (Wayback), the 1995-97 news photos of the compound (reverse search to find original agency/date), SunCalc to sanity-check photo timing, and FOIA/court PDFs (OCRmyPDF locally, then Claude pdf-reading).
- Pinpoint or Zotero are lighter-weight than DocumentCloud for a solo writer.

### Gaps
- DocumentCloud's eligibility rules for independent writers (upload verification) not confirmed: the help page was JS-only and returned nothing.
- No Bellingcat-specific guide on verifying historical (pre-2000) aerial imagery was fetched.

## Ethics and safety guidance

### Takeaway
Extremism-coverage guidance converges on: don't link to extremist sites or manifestos, use your own words ("white supremacy") instead of the group's labels, name perpetrators sparingly, paraphrase coded language, and cover funding and history. For a compound that still exists with residents, the 3D model should stay historical (1990s) and avoid present-day surveillance of people.

### Cited Findings
- Don't link directly to white supremacist websites or manifestos; consider "strategic silence"; don't let the groups set the terms or self-describe; "Call it white supremacy"; name perpetrators sparingly (some newsrooms name once, never in headlines); paraphrase coded language; cover history and funding — [Journalist's Resource tip sheet](https://journalistsresource.org/tip-sheets/reporting/white-supremacy-alt-right-wing-tips/)
- Additional guides found (not opened): Protect Democracy "Reporting on Extremism" media guide, updated July 2026 — [PDF](https://protectdemocracy.org/wp-content/uploads/2026/07/Final_Reporting-on-Extremism.pdf); SPLC guide to reporting on hard-right movements — [SPLC](https://www.splcenter.org/resources/guides/reporting-hard-right-hate-extremist-movements/); ADL "10 tips for journalists newly covering extremists" — [ADL](https://www.adl.org/resources/article/10-tips-journalists-newly-covering-extremists); First Draft responsible-reporting guide — [PDF](https://firstdraftnews.org/wp-content/uploads/2019/10/Responsible_Reporting_Digital_AW-1.pdf); CPJ on journalists' personal risk covering US white supremacists — [CPJ](https://cpj.org/2018/03/journalists-covering-us-white-supremacists-must-we/amp/)
- Bellingcat toolkit includes an online safety page under Resources — [toolkit](https://bellingcat.gitbook.io/toolkit/llms.txt)

### Inferences
- Practical rules for this project: model the compound as of a documented historical date; don't publish current residents' names, vehicles, or present-day imagery close-ups; cite archived copies (Wayback) rather than live extremist URLs; the writer should consider his own exposure (CPJ guidance) since he publishes under a pen name tied to his real identity.

### Gaps
- Did not find a specific SPJ document on extremist coverage; SPJ Code of Ethics ("minimize harm") not fetched. Did not fetch Bellingcat's own published ethics guidance on private individuals.

## AI-assistant side: what a Claude workflow can do; QGIS/Cesium MCP servers

### Takeaway
Two verified add-ons fit this project directly: Cesium's official `CesiumGS/cesiumjs-skills` plugin for Claude Code (14 CesiumJS skills), and `jjsantos01/qgis_mcp`, a QGIS MCP server modeled on BlenderMCP. Together with the user's existing Blender MCP, Claude could drive georeferenced layers in QGIS, model buildings in Blender, and write the Cesium scene code.

### Cited Findings
- `CesiumGS/cesiumjs-skills`: "14 domain skills for AI-assisted CesiumJS development." Install in Claude Code: `claude plugin marketplace add CesiumGS/cesiumjs-skills`, or `/plugin` → Add Marketplace → install `cesiumjs-skills` → `/reload-plugins`. The same page lists a "Cesium ion MCP server" in the ion docs ("Connect Your AI Client") — [Cesium "Build a CesiumJS app with AI"](https://cesium.com/learn/cesiumjs-learn/build-a-cesiumjs-app-with-ai/); repo [github.com/CesiumGS/cesiumjs-skills](https://github.com/CesiumGS/cesiumjs-skills); community announcement — [Cesium forum](https://community.cesium.com/t/new-tutorials-build-cesiumjs-apps-with-ai-coding-agents/46609)
- A separate `CesiumGS/cesium-ai-integrations` repo was announced on the Cesium forum — [forum](https://community.cesium.com/t/announcement-new-repository-cesium-ai-integrations/45488) (not opened). A third-party `gaopengbin/cesium-mcp` also exists — [CLAUDE.md](https://cdn.jsdelivr.net/gh/gaopengbin/cesium-mcp@main/CLAUDE.md) (not reviewed)
- `jjsantos01/qgis_mcp`: QGIS plugin (socket server) + Python MCP server, based on BlenderMCP. Tools: ping, get_qgis_info, load_project, create_new_project, get_project_info, add_vector_layer, add_raster_layer, get_layers, remove_layer, zoom_to_layer, get_layer_features, execute_processing, save_project, render_map, execute_code. Needs QGIS 3.x (only tested on 3.22), Python 3.10+, uv, Claude Desktop config. Warns that `execute_code` runs arbitrary Python: "be very cautious" — [README](https://cdn.jsdelivr.net/gh/jjsantos01/qgis_mcp@main/README.md); [GitHub](https://github.com/jjsantos01/qgis_mcp)
- Other QGIS MCP variants exist: a QGIS plugin repo entry "qgis_mcp_plugin" v0.9.1 — [plugins.qgis.org](https://plugins.qgis.org/plugins/qgis_mcp_plugin/version/0.9.1/json); "qgis_agent_mcp" — [plugins.qgis.org](https://plugins.qgis.org/plugins/qgis_agent_mcp/json); nkarasiak qgis-mcp — [LobeHub](https://lobehub.com/mcp/nkarasiak-qgis-mcp) (none reviewed)

### Inferences (mapping to skills the user already has; capabilities are from the task brief, not independently verified)
- deep-research: background chronology and source-finding.
- pdf-reading / file-reading: read OCR'd court records, congressional reports, FOIA releases (run OCRmyPDF first on scans).
- watch: pull frames and transcripts from archival news segments or documentaries about Elohim City for reference geometry and quotes (check rights before republishing frames).
- Blender MCP + blender-agent-assets-windows: build low-poly period structures from georeferenced aerial footprints; export glTF for Cesium (Cesium accepts glTF models).
- cesiumjs-skills (new, to install): write the Cesium/GEV scene — clipping polygon over the compound, split-screen aerials, camera tour.
- qgis_mcp (optional, to install): have Claude load GeoTIFFs, digitize footprints, export GeoJSON for Cesium clipping polygons. Lean choice: skip it if manual georeferencing of a few frames is enough.
- dataviz / frontend-design / artifacts: build the standalone companion page (Cesium embed + timeline) as a Claude artifact or GitHub Pages site.
- sa-routh-politics-voice + ai-tells-scrub: essay draft and cleanup; sa-routh-tech-voice for a separate "how I built it" post.
- video-making: render a flythrough for Medium (video URLs embed via Embed.ly).

### Gaps
- Did not verify the commit recency/maintenance status of qgis_mcp or its compatibility with current QGIS (3.40+/4.x).
- Cesium ion MCP server URL and capabilities not confirmed.
- Did not verify the Bilawal Sidhu "gods-eye-view" repo internals (whether it exposes clipping/split or custom glTF loading); outside this researcher's scope.

## Recommended lean toolkit (summary table; costs per cited sources or marked unverified)

| Tool | Job in this project | Cost | Learning curve |
|---|---|---|---|
| QGIS Georeferencer | Pin 1990s aerial frames / old topos to coordinates; digitize footprints | Free | Medium (half-day tutorial) |
| USGS EarthExplorer | Source historical aerial frames | Free (unverified download steps) | Low-medium |
| PDAL + USGS 3DEP EPT | Bare-earth terrain/LiDAR for the site | Free (public bucket) | Medium-high (CLI pipelines) |
| CesiumJS / GEV | 3D scene; ClippingPolygonCollection + split imagery | Free library; ion tier limits unverified | Medium |
| cesiumjs-skills (Claude Code plugin) | Claude writes correct CesiumJS code | Free | Low |
| Blender + Blender MCP | Period building reconstruction -> glTF | Free | Already in place |
| qgis_mcp (optional) | Claude drives QGIS | Free, unmaintained-status unknown | Medium setup |
| TimelineJS/TimelineNG, JuxtaposeJS | Medium-embeddable chronology and before/after slider | Free | Low |
| Wayback / archive.today / TinEye / Google Lens / SunCalc | Archived pages, photo verification | Free | Low |
| OCRmyPDF (+ Claude pdf-reading) | Searchable FOIA/court PDFs | Free | Low |
| Zotero or Pinpoint | Source management | Free | Low |
