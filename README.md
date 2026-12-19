# Elohim-GEV

Research and writing for a historical 3D model of Elohim City, the Christian Identity compound in Adair County, Oklahoma, and a Medium essay about using open-source intelligence (OSINT) tools like [God's Eye View](https://github.com/bilawalsidhu/gods-eye-view) to model it.

The project covers public geography and the site's documented history, including its ties to the 1995 Oklahoma City bombing investigation. It does not cover current residents, parcel owners or access routes.

## What's here

| Folder | Contents |
|---|---|
| `essay/` | Draft Medium essay: "A Spy Satellite App Can Map Elohim City to the Inch. It Can't Tell You What Happened There." |
| `reports/Gods Eye View for Elohim City.md` | What God's Eye View can and can't do at this site, Google 3D Tiles terms, USGS LiDAR and imagery coverage, the Cesium ion + Blender pipeline, and the documented vs. disputed history |
| `reports/Elohim City OSINT sources and tools.md` (+ `.docx`) | Older imagery back to 1939 (OSU flights, CORONA, 1973 topo, USDA, NHAP, Landsat), primary-document archives, Medium embed options, Cesium and QGIS add-ons, and a "start here" list |
| `research-notes/` | The source notes behind each report, with inline citations |
| `sources.md` | Every cited source in one list: official findings, reporting, advocacy archives (documents, not findings), geodata, tools |
| `data/annotations.geojson` | Site-level pins tagged `established`, `alleged` or `disputed`, with summary and sources. Loads in God's Eye View (Tools ▸ Import) and in the viewer |
| `data/timeline.json` | The same history as a TimelineJS timeline, grouped by tier |
| `data/fetch.sh` | Downloads the USGS elevation tiles (2016 and 2022-23 LiDAR), the 1973 and 2022 topo maps, and with `--naip` the 2023 NAIP photo (~2 GB) into `data/raw/` |
| `viewer/index.html` | CesiumJS page: custom terrain, a then/now imagery slider, and the pins. Settings in `viewer/config.js` |
| `viewer/timeline.html` | Hosts the timeline so it has a URL to link or embed |

## Pipeline in short

1. Terrain: USGS 3DEP 1 m DEM (`OK_Statewide_D22`, flown Dec 2022 to Jan 2023) uploaded to Cesium ion with the mean-sea-level height setting.
2. Imagery: 1990s USGS DOQQ for "then," 2023 NAIP (0.3 m) for "now," as two switchable layers. Older layers (1939/1964 OSU flights, CORONA, 1973 topo) need georeferencing in QGIS first.
3. Buildings: traced by hand in Blender per era, exported as glTF. No public site plan exists, so building identities are interpretation.
4. Viewer: a small CesiumJS page for the model; God's Eye View for Director camera tours.
5. Video: export a Director tour's cameras with GEV's `tools/export-blender-camera.mjs` (camera-only `.usda`, opened by Blender's USD importer) and render the 1995 model along the same path.

### God's Eye View features this project uses

- **Data Library** (DATA LAYERS ▸ Browse data library): NAIP and USGS topo are built in. `data/annotations.geojson` can become a library `dataset` entry once it sits at a public URL.
- **Director**: camera tours with data packs (GeoJSON, a PNG up to 4096 px draped at a set height, media). Use it for the 1995 DOQQ overlay.
- **Blender camera export**: see `docs/BLENDER-CAMERAS.md` in the GEV repo. `--origin` takes WGS84 ellipsoid height; shots must stay within 100 km of it.
- **MCP server**: `claude mcp add gods-eye-view -- node <path>/server/mcp/stdio.js --api-base http://localhost:4173`. `get_terrain_height` gives ground, geoid and ellipsoid heights for overlay and export heights.
- Not supported in the UI: loading your own glTF or 3D Tiles, or time-stamped KML.

Google Photorealistic 3D Tiles can't be cached or used to derive models, so they're a live backdrop only.

## Running the viewer

```bash
bash data/fetch.sh               # elevation + topo maps into data/raw/
python3 -m http.server 8000      # from the repo root
# open http://localhost:8000/viewer/  and  http://localhost:8000/viewer/timeline.html
```

Without settings, the viewer shows OpenStreetMap on a flat globe with the pins. For the full version, upload the DEM and the two photos to Cesium ion, then put a URL-restricted ion token and the three asset IDs in `viewer/config.js`. Upload the DEM with the mean-sea-level height setting so pins and models don't float.

The pins all sit on the 2020 census reference point because no public site plan exists. The camera opens at the scale of the hollow, not individual buildings.

Medium can't run scripts, so link the viewer from the essay. Turning on GitHub Pages (Settings ▸ Pages ▸ `main`, root) gives both pages a public URL. On a free GitHub plan, Pages only works on a public repo.
