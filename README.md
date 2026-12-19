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
| `scripts/md_tables_to_docx_fix.py` | Fixes tables in a pandoc-made .docx: borders, header shading, fixed widths, US Letter page |

## Pipeline in short

1. Terrain: USGS 3DEP 1 m DEM (`OK_Statewide_D22`, flown Dec 2022 to Jan 2023) uploaded to Cesium ion with the mean-sea-level height setting.
2. Imagery: 1990s USGS DOQQ for "then," 2023 NAIP (0.3 m) for "now," as two switchable layers. Older layers (1939/1964 OSU flights, CORONA, 1973 topo) need georeferencing in QGIS first.
3. Buildings: traced by hand in Blender per era, exported as glTF. No public site plan exists, so building identities are interpretation.
4. Viewer: a small CesiumJS page for the model; God's Eye View for Director camera tours.

Google Photorealistic 3D Tiles can't be cached or used to derive models, so they're a live backdrop only.

## Rebuilding the Word file

```bash
pandoc "reports/Elohim City OSINT sources and tools.md" \
  -f markdown-tex_math_dollars-tex_math_single_backslash -o raw.docx
python3 scripts/md_tables_to_docx_fix.py raw.docx "reports/Elohim City OSINT sources and tools.docx"
```

The script's column widths are set for this report's two tables.
