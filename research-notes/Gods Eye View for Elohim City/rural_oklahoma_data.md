# 3D and Imagery Data Coverage for the Elohim City Area (Adair/Sequoyah County, OK)

Reference point used for all coverage checks: Elohim City census-designated place, 35.645506 N, -94.5151294 W, Adair County, on the USGS "Big Round Mountain" 7.5' quad — [MyTopo / GNIS feature page](https://geo.mytopo.com/feature/oklahoma/adair/census/2806997/elohim-city-census-designated-place/). This is the CDP's GNIS point, not a surveyed footprint of the compound. In UTM zone 15N (NAD83) it works out to about E 362,830 / N 3,945,690 (my own calculation), which falls in USGS 1 m DEM tile `x36y395`.

## Q1. Does Google Photorealistic 3D Tiles coverage reach rural Adair/Sequoyah County?

### Takeaway
Probably not. Google says photorealistic "3D surface" data (meshed buildings and trees) covers only the areas marked on its coverage map, while 3D terrain covers the whole world. Outside the surface-coverage areas, you get terrain with imagery draped over it. I could not load the interactive map to check this exact point, so the hobbyist should check it by hand.

### Cited Findings
- Google's Maps JS 3D coverage page says "3D terrain data is available worldwide" but "3D surface data is limited to the areas highlighted in blue on the map." It tells users to search the map for a specific location, and says coverage data updates daily at 11:00 UTC — [Google Maps Platform 3D coverage](https://developers.google.com/maps/documentation/javascript/3d/coverage)
- The coverage page does not name Oklahoma or rural US areas. Outside surface coverage, it implies terrain still renders but buildings and trees do not — [Google Maps Platform 3D coverage](https://developers.google.com/maps/documentation/javascript/3d/coverage)
- The Photorealistic 3D Tiles overview page ([developers.google.com](https://developers.google.com/maps/documentation/tile/3d-tiles-overview)) could not be fetched (robots-disallowed), so I have no direct quote from it.

### Inferences
- A remote, wooded, unincorporated settlement in the Ozark foothills is very unlikely to be in the photogrammetric mesh. The nearest likely candidates are larger metros such as Fort Smith AR or Tulsa, but this is not verified. Expect satellite imagery on a terrain model, with no building geometry.
- Even if there were coverage, Google tiles only show the present day. They can't show the 1990s, and their terms limit exporting or offline use. They suit a "today" reference layer in CesiumJS, not building a model.

### Gaps
- I could not open the interactive coverage map (it's JS-rendered), so whether 35.6455, -94.5151 is covered is unconfirmed. Manual check: open the coverage map on the page above, or load Google 3D Tiles in CesiumJS or Google Earth and see whether buildings show as meshes.

## Q2. USGS 3DEP LiDAR for Adair and Sequoyah Counties

### Takeaway
Yes, the site has good modern LiDAR. The **OK_Statewide_D22** 3DEP project (Fugro, QL2, collected Dec 2022 – Jan 2023, leaf-off) covers it, and USGS has published a **1 m bare-earth DEM tile (`USGS_1M_15_x36y395_OK_Statewide_D22.tif`)** that contains the Elohim City point, along with all the tiles around it. A second, older 1 m DEM for the same tile comes from FEMA Region 6's North Corridor project (`OK_North_Corridor_B4_2017`, about 2016–17). That gives two LiDAR epochs for comparing changes, both of them post-1990s. No LiDAR from the 1990s exists here.

### Cited Findings
- OK_Statewide_D22: primary contractor Fugro Geospatial; Lidar Base Specification 2023 rev. A; LAS 1.4; linear-mode lidar (Riegl VQ-1560ii / VQ-780ii sensors); project collection 12-14-2022 to 01-26-2023; work units are **Quality Level 2**; DEM vertical datum GEOID18; DEM product hydro-flattened — [USGS OK_Statewide_D22 Project Report (PDF)](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/metadata/OK_Statewide_D22/USGS_OK_Statewide_D22_Project_Report.pdf)
- Tested accuracy: point cloud NVA RMSEz 3.69 cm (required 10.0 cm); DEM NVA RMSEz 3.77 cm; DEM VVA at 95th percentile 13.86 cm (required 30 cm). Classes: 1 unclassified, 2 ground, 7 low noise, 9 water, 17 bridge deck, 18 high noise, 20 ignored ground. Buildings and vegetation are **not** separately classified (they sit in class 1) — [same report](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/metadata/OK_Statewide_D22/USGS_OK_Statewide_D22_Project_Report.pdf)
- The project has 4 work units (OK_Statewide_1_D22 … _4_D22) — [USGS metadata directory](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/metadata/OK_Statewide_D22/)
- The 1 m DEM tiles `USGS_1M_15_x35y394` through `x36y396` (including `x36y395`, which holds the reference point) exist under the project, with a matching `x36y395_OK_Statewide_D22.xml` metadata file — [USGS 1m Projects / OK_Statewide_D22 / TIFF](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/1m/Projects/OK_Statewide_D22/TIFF/) (directory listing checked Dec 2026)
- The same project also has LPC (point cloud) and OPR (original product resolution DEM) folders — [LPC Projects](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/), [OPR Projects](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/OPR/Projects/)
- **A second, older LiDAR epoch also covers the site:** the 1 m project `OK_North_Corridor_B4_2017` (the OK part of the FEMA Region 6 "AR_North_Corridor_FEMA_R6_Lidar_2016_D17" project) has 1 m tiles x36y392–x36y396, **including `x36y395`** — [USGS 1m OK_North_Corridor_B4_2017 TIFF directory](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/1m/Projects/OK_North_Corridor_B4_2017/TIFF/); parent LPC/OPR project `AR_North_Corridor_FEMA_R6_Lidar_2016_D17` — [USGS LPC Projects](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/). Its quality level and exact acquisition dates were not checked. The project name suggests a 2016 collection with 2017 delivery, and FEMA R6 projects of that era were generally QL2 (unverified).
- The OK_Woodward_FEMA_R6 2016 UTM15 blocks (B3–B6) have 1 m tiles elsewhere in eastern OK but not x36y395 — [USGS 1m Projects index](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/1m/Projects/)
- A newer OK project, OK_ArkansasCacheLCimarron_D25, exists in the metadata directory. Its extent was not checked — [USGS metadata dir](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/metadata/OK_ArkansasCacheLCimarron_D25/)
- Download routes named on USGS pages: The National Map Downloader (https://apps.nationalmap.gov/downloader/) and LidarExplorer (https://apps.nationalmap.gov/lidar-explorer/) — [USGS metadata pages](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/metadata/OK_Statewide_D22/)
- OpenTopography serves 3DEP point clouds from the AWS Public Dataset (Entwine/EPT, migrated by Hobu and USACE CRREL), with on-demand subsetting, gridding to DEMs, and visualization tools. During the 2020 pilot, 3DEP access was limited to .edu users with a 150M-point job cap, and non-academic users were pointed to OT+ — [OpenTopography 3DEP pilot announcement](https://opentopography.org/node/3321). OpenTopography also later added the USGS 3DEP standard DEMs — [OpenTopography news](https://opentopography.org/news/USGS-3DEP-DEMs-now-available)
- 3DEP point clouds are also a free AWS public dataset — [USGS news](https://www.usgs.gov/news/usgs-3dep-lidar-point-cloud-now-available-amazon-public-dataset)

### Inferences
- For the "today" terrain, the 1 m DEM tile x36y395 (10 km × 10 km, UTM 15N) is enough by itself. Grab x35/x36 × y394–y396 for buffer, since the reference point is near the tile's west/south interior and the Sequoyah line is south.
- Because the collection was leaf-off in winter, bare-earth ground should be good under the oak-hickory canopy. Building rooftops and trees can be pulled from class 1 points (first returns) or by computing a DSM in PDAL or OpenTopography. Buildings are not pre-classified, so rooflines need manual or heuristic extraction.
- The DEM reflects 2022–23 ground. Earthworks such as roads and pads are modern, so a "1990s" terrain is mostly the same landform with today's roads and clearings edited back using 1990s photos.
- QL2 means at least 2 pts/m² nominal (per the 3DEP spec; not restated in this report excerpt).

### Gaps
- I could not confirm which of the 4 work units (and so the exact acquisition dates) covers x36y395. The project-level window is Dec 2022 – Jan 2023. TNM API and 3DEP index queries timed out.
- The 2020 OpenTopography access rules (.edu only) may have changed. Current non-academic access terms for 3DEP on OpenTopography were not checked.
- I found no county-specific (Adair or Sequoyah) older lidar (pre-2016) for this tile. A "DCS Terrain Submission for Adair, OK" FEMA dataset exists ([data.amerigeoss.org](https://data.amerigeoss.org/dataset/dcs-terrain-submission-for-adair-ok)) but was not inspected.

## Q3. Historical imagery (1990s vs today)

### Takeaway
Free 1990s imagery exists from USGS EROS through EarthExplorer: **NAPP** aerial photos (1987–2007, 1:40,000, B&W and color-infrared, free medium/high-res scans) and **DOQ/DOQQ** orthophotos (1987–2006, 1 m, nationwide quarter-quad coverage finished in 2004). For the present, **NAIP** for this exact spot is confirmed for 2010, 2013, 2015, 2017 (1 m), 2019, 2021, 2025 (0.6 m), and 2023 (0.3 m). Google Earth Pro's historical slider varies by location and must be checked by hand.

### Cited Findings
- DOQs: 1987–2006, 1 m ground resolution; B&W (8-bit), natural color, or CIR (24-bit); 3.75' quarter-quad coverage nationwide finished in 2004; distributed as .tgz via EarthExplorer (Aerial Imagery category) and GloVis; B&W quarter-quad about 40–45 MB — [USGS EROS DOQ page](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-digital-orthophoto-quadrangle-doqs)
- NAPP: 1987–2007, more than 1.3M images, flown at 20,000 ft with a 6" lens, scale 1:40,000, B&W and CIR. Medium-res (400 dpi) and existing high-res (1,000 dpi) scans download free from EarthExplorer. On-demand film scans cost $30/frame plus $5 handling — [USGS EROS NAPP page](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-national-aerial-photography-program-napp)
- NAIP: 2003–present; 1 m GSD in 2003–2017, 0.6 m standard since 2018; 5-year cycle at first, at most 3 years since 2009; GeoTIFF/JPEG2000 downloads in EarthExplorer — [USGS EROS NAIP page](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-national-agriculture-imagery-program-naip)
- NAIP items intersecting 35.6455 N, -94.5151 W (quarter-quad `3509420_se`, UTM 15): 2010-08-04 (1.0 m), 2013-08-19 (1.0 m), 2015-08-09 (1.0 m), 2017-09-13 (1.0 m), 2019-08-12 (0.6 m), 2021-09-01 (0.6 m), 2023-08-02 (**0.3 m**), 2025-10-05 (0.6 m) — [Microsoft Planetary Computer NAIP STAC API](https://planetarycomputer.microsoft.com/api/stac/v1/search) (queried Dec 2026)
- NAIP 2021 Oklahoma 4-band metadata record — [NOAA InPort](https://fisheries.noaa.gov/inport/item/69002); FSA NAIP coverage map — [USDA FPAC](https://fpacbc.usda.gov/geospatial-services/customer-services/naip-coverage-map)
- Google Earth (web) historical imagery: switch to Satellite, open Historical imagery, and use the timeline. "Global coverage varies." 3D buildings turn off while historical imagery is on — [Google Earth historical imagery help](https://developers.google.com/maps/documentation/earth/historical-imagery)

### Inferences
- The best "1990s" base is the DOQQ (1 m, already orthorectified, mid-1990s for most of Oklahoma) for the Big Round Mountain quad SE/NE quarters. It can be dropped straight onto the DEM. NAPP frames have more detail (1:40k film scanned at 1,000 dpi gives roughly 1 m or finer) but are not orthorectified, so they need georeferencing in QGIS before draping. NAPP stereo pairs could also in principle give 1990s structure heights through photogrammetry.
- The 2023 NAIP at 0.3 m is the best free "today" orthophoto for this spot and is good for tracing building footprints.
- EarthExplorer requires a free USGS login. Search with the lat/long or the Big Round Mountain quad name, then pick datasets: Aerial Imagery > DOQ, NAPP, NAIP, Aerial Photo Single Frames.

### Gaps
- Which exact 1990s DOQQ/NAPP dates exist for the Big Round Mountain quad was not checked (EarthExplorer requires a login and interactive search).
- NAIP years before 2010 (2003–2008) for this spot are not in the Planetary Computer results. They may exist in EarthExplorer or the USDA APFO archive but are unconfirmed.
- What Google Earth Pro's historical timeline holds for this spot (e.g., whether 1995 USGS imagery shows up) is unverified and must be checked in the desktop app.

## Q4. Free 3D terrain sources for CesiumJS and Blender

### Takeaway
CesiumJS: use Cesium World Terrain as the base, or upload the USGS 1 m GeoTIFF to Cesium ion as custom terrain, optionally merged with Cesium World Terrain. Blender: BlenderGIS imports GeoTIFF DEMs as terrain and can fetch SRTM (needs a free OpenTopography API key).

### Cited Findings
- Cesium ion terrain tiler accepts GeoTIFF, .flt, .asc, .img, USGS ASCII DEM, DTED, and more. GeoTIFFs must be single-band elevation and georeferenced, and are reprojected to EPSG:4326 before tiling — [Cesium ion terrain tiling](https://cesium.com/learn/3d-tiling/ion-tile-terrain/)
- Custom terrain can be layered on Cesium World Terrain ("uses your heights where your data is defined and the base layer elsewhere"). Heights are ellipsoid-relative, so an MSL raster (like the USGS DEM in NAVD88/GEOID18) needs the "mean sea level" height reference set on upload. Imagery is draped at runtime in CesiumJS — [Cesium ion terrain tiling](https://cesium.com/learn/3d-tiling/ion-tile-terrain/)
- Cesium ion also tiles imagery (GeoTIFF orthophotos) — [Cesium ion imagery tiling](https://cesium.com/learn/3d-tiling/ion-tile-imagery/); supported formats list — [Tiler data formats](https://cesium.com/learn/3d-tiling/tiler-data-formats/)
- BlenderGIS (domlysz): imports GeoTIFF DEMs and georeferenced rasters, builds 3D terrain, displays dynamic web basemaps in the viewport, and fetches SRTM elevation through OpenTopography (free API key needed since 2022). Minimum Blender 2.83; about 9.5k stars, 298 open issues — [BlenderGIS GitHub](https://github.com/domlysz/BlenderGIS)

### Inferences
- SRTM (30 m) and Cesium World Terrain would wash out the small-scale features of a hillside compound. The USGS 1 m DEM is the right source.
- Cesium ion's free (Community) tier limits were not stated on the fetched page. A single 10 km 1 m tile is small (about 100M cells) and is likely well within hobby limits, but this is unverified.

### Gaps
- Cesium ion free-tier storage limits and current pricing were not checked.
- BlenderGIS compatibility with Blender 4.x was not confirmed. Its maintenance status is unclear from the repo page.

## Q5. Pipeline options (DEM + orthophoto to 3D model to web viewer)

### Takeaway
Two practical free pipelines. (A) Cesium-native: upload the USGS 1 m DEM as ion terrain on top of Cesium World Terrain, upload NAIP 2023 (today) and a 1990s DOQQ as two ion imagery assets, and toggle between them in CesiumJS. Optionally add hand-modeled glTF buildings or a 3D Tiles mesh. (B) Blender-first: import the DEM and ortho with BlenderGIS, model structures for each era, export glTF, and view in CesiumJS (positioned with a model matrix or ion upload) or a plain three.js viewer.

### Cited Findings
- Terrain and imagery uploads plus World Terrain merging — [Cesium ion terrain](https://cesium.com/learn/3d-tiling/ion-tile-terrain/), [Cesium ion imagery](https://cesium.com/learn/3d-tiling/ion-tile-imagery/)
- Cesium ion tiles many 3D model formats into 3D Tiles — [Tiler data formats](https://cesium.com/learn/3d-tiling/tiler-data-formats/)
- Source data: USGS 1 m DEM / LPC (OK_Statewide_D22) — [USGS 1m TIFF directory](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/1m/Projects/OK_Statewide_D22/TIFF/); NAIP/DOQ/NAPP via EarthExplorer — [USGS EROS NAIP](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-national-agriculture-imagery-program-naip), [DOQ](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-digital-orthophoto-quadrangle-doqs), [NAPP](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-national-aerial-photography-program-napp)

### Inferences (suggested steps; my synthesis, not sourced procedures)
1. Download `USGS_1M_15_x36y395_OK_Statewide_D22.tif` (plus neighbors) from TNM Downloader or rockyweb. Clip to roughly 2 km around the site in QGIS or GDAL (`gdalwarp -te ...`).
2. Optional DSM / building heights: pull LPC tiles (TNM or OpenTopography), then use PDAL to grid first returns into a DSM. Subtract the DEM to get structure and canopy heights for the "today" state.
3. Today ortho: NAIP 2023 0.3 m (`ok_m_3509420_se_15_030_20230802`) from EarthExplorer or Planetary Computer. 1990s ortho: DOQQ for the Big Round Mountain quad from EarthExplorer. Supplement with NAPP frames georeferenced in QGIS.
4. Cesium path: upload the DEM (height reference MSL, base Cesium World Terrain) and both orthos to ion, then add an imagery-layer toggle or split slider in CesiumJS for 1990s vs today.
5. Blender path: BlenderGIS sets the scene CRS to UTM 15N (EPSG:26915 or 6344), imports the DEM as a mesh, and drapes the ortho. Trace footprints from each era and extrude them, export glTF, then upload to ion as 3D Tiles or place in CesiumJS by lon/lat.
6. Vertical datum: the USGS DEM uses NAVD88 (GEOID18) orthometric heights and Cesium uses the ellipsoid. Set the height reference on ion upload, or models will float or sink by about 28 m (geoid offset in this region; approximate, unverified).

### Gaps
- No public source gives building or structure geometry for this site in either era. Structures must be modeled by hand from orthophotos and LiDAR.
- Google 3D Tiles can't be used for a historical comparison, and its terms restrict extraction. They're only an optional live layer.
