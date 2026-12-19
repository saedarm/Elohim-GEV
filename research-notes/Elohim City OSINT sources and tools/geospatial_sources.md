# Historical geospatial OSINT sources for rural Adair County, OK (Elohim City area, Big Round Mountain 7.5' quad)

Scope: free/public sources beyond 3DEP LiDAR, DOQ/DOQQ, NAPP and NAIP (already known). Public historical geography only. No current residents or parcel owners are named here, and none should be published.

## Declassified satellite imagery (CORONA, KH-7, KH-9) via USGS EarthExplorer

### Takeaway
CORONA (1960-72) is the only imagery source that can show the land before the 1973 founding from orbit; KH-9 (1973-80) covers the founding decade. Already-scanned frames are free on EarthExplorer; unscanned frames cost $30 each to scan. Whether frames actually exist over this spot has to be checked in EarthExplorer itself.

### Cited Findings
- Declass 1 = CORONA (KH-1 to KH-4B), ARGON (KH-5), LANYARD (KH-6), collected 1960-1972 — [USGS EROS Declass 1](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-declassified-data-declassified-satellite-imagery-1)
- Best ground resolution by mission: KH-4 (1962-63) 25 ft; KH-4A (Aug 1963-Sep 1969) 9 ft; KH-4B (Sep 1967-May 1972) 6 ft; KH-6 (Jul-Aug 1963) 6 ft; ARGON 460 ft — [USGS EROS Declass 1](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-declassified-data-declassified-satellite-imagery-1)
- Existing digital files are free to search, preview and download in EarthExplorer (category "Declassified Data" > "Declass 1"); frames not yet digitized cost $30.00 per frame to scan on demand — [USGS EROS Declass 1](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-declassified-data-declassified-satellite-imagery-1)
- Files are black-and-white TIFFs at 7-micron (3,600 dpi) or 14-micron (1,800 dpi); a CORONA frame is ~80 MB x 4 files at 14 micron, ~319 MB x 4 at 7 micron. Images are NOT georeferenced; scanning applies no geocorrection — [USGS EROS Declass 1](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-declassified-data-declassified-satellite-imagery-1)
- USGS advises previewing browse images first to check area and cloud cover; NARA holds the original film — [USGS EROS Declass 1](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-declassified-data-declassified-satellite-imagery-1)
- Declass 2: KH-7 surveillance July 1963-June 1967, ~2-4 ft resolution; KH-9 mapping camera March 1973-October 1980, ~20-30 ft. Same pricing: existing scans free, $30.00/frame for high-res scan. Coverage maps available as shapefile/KML — [USGS EROS Declass 2](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-declassified-data-declassified-satellite-imagery-2)
- There is also a Declass 3 collection page at USGS (not fetched in detail) — [USGS EROS Declass 3](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-declassified-data-declassified-satellite-imagery-3)

### Inferences
- For a "before" picture, the useful target is a KH-4A or KH-4B frame (1963-1972, 6-9 ft): enough to see field clearings, roads and larger buildings, not individual small structures.
- KH-9 at 20-30 ft is roughly comparable to early Landsat-plus; it can show clearings in the 1973-80 window but probably not buildings.
- KH-7 (2-4 ft) would be the sharpest pre-1973 image, but KH-7 targeted foreign intelligence sites, so a hit over rural eastern Oklahoma is unlikely (unverified — check the coverage KML).
- Georeferencing must be done by hand (e.g., QGIS Georeferencer using road junctions and the Illinois River/creek lines matched against the 1973 topo or NAIP).

### Gaps
- Did not confirm actual frame coverage over 35.6455 N, 94.5151 W. The USGS pages describe worldwide collections but do not list US coverage density; the user must draw an AOI in EarthExplorer and check Declass 1/2/3 results.

## Older aerial photography (1930s-1980s): USGS NHAP, USDA FSA/ASCS film, Oklahoma archives

### Takeaway
There is a likely continuous aerial record for Adair County: 1939/40 and 1964 county flights (OSU), state-held flights 1934-1982 (OGS, OU), USDA film 1955-1992, and NHAP 1980-89 (free medium-res on EarthExplorer). The 1964 flight is the best pre-founding baseline; NHAP gives the 1980s view around the time of the 1995 Oklahoma City bombing investigation era.

### Cited Findings
- NHAP: 1980-1989, ~500,000 images flown at 40,000 ft over the conterminous US; B&W at 1:80,000, color infrared at 1:58,000 — [USGS EROS NHAP](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-national-high-altitude-photography-nhap)
- NHAP medium-resolution (63 micron / 400 dpi) and existing 25-micron scans are free on EarthExplorer; on-demand high-res scans cost $30.00/frame plus $5.00 handling per request — [USGS EROS NHAP](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-aerial-photography-national-high-altitude-photography-nhap)
- USDA (Geospatial Enterprise Operations, the successor ordering office to APFO) film holdings: NAPP 1987-2007, NHAP 1980-1989, FSA & NRCS 1970-1992 and 1955-1991, Forest Service 1955-2012; its Historical Availability catalog covers 1955 to present; pre-1955 imagery goes through the National Archives (carto@nara.gov) — [USDA FPAC How to Order Aerial Imagery (2025-03)](https://www.fpacbc.usda.gov/sites/default/files/2025-04/How-To-Order-Aerial-Imagery-Products_2025-03.pdf)
- USDA orders: give an address/KMZ/shapefile AOI and years; you receive full un-cropped frames as non-georeferenced TIFs; pay via Pay.gov; contact geo.sales@usda.gov — [USDA FPAC How to Order](https://www.fpacbc.usda.gov/sites/default/files/2025-04/How-To-Order-Aerial-Imagery-Products_2025-03.pdf)
- USDA price list (effective Feb 1, 2025): 10"x10" image scan $13.00, 12.5 micron (2,136 dpi) TIF; prepayment required — [FPAC-ISD-441A price list](https://www.fpacbc.usda.gov/sites/default/files/2025-04/fpac-isd-441a-2025-02-19.pdf)
- OSU McCasland Maps and Spatial Data holds Adair County aerial photos for 1939/1940 and 1964, each with a georeferenced index viewable in an OSU ArcGIS viewer; request photos by emailing lib-map@okstate.edu with county, year and area (township-range-section or lat/long); usually delivered in under two business days — [OSU Library aerial photos](https://info.library.okstate.edu/map-room/aerial-photos)
- Oklahoma Geological Survey Data Library (Oklahoma Petroleum Information Center) holds aerial photos from 1934-1982 inventoried by county; downloadable XLS inventory; staff handle scan requests; cost not stated — [OGS aerial photographs](https://ou.edu/ogs/data/aerialphotographs)
- OGS also points to the Oklahoma Historical Aerial Digitization Project (OHADP), run by the Oklahoma Corporation Commission with other agencies, which provides historical aerial photos as an FTP download — [OGS aerial photographs](https://ou.edu/ogs/data/aerialphotographs); [OHADP StoryMap](https://storymaps.arcgis.com/stories/86dde1472f0d48ed9c234cbb4a6285ce)
- OU Libraries' statewide aerial photo guide: ~12,000 Oklahoma aerial photos with full-text access via SHAREOK since Jan 2019; county key sheets at the National Archives; holdings at ODL, OGS, OSU; county tables list flights 1934-1982 — [OU Libraries aerial guide](https://guides.ou.edu/aerial)
- OKMaps is OSU Library's map portal — [OKMaps](https://www.library.okstate.edu/okmaps/)

### Inferences
- Suggested baseline sequence: 1939/40 (OSU) → 1964 (OSU) → CORONA 1960s → USDA 1970s FSA film (post-founding) → NHAP 1980s → DOQQ 1990s → NAIP.
- Cheapest path: NHAP medium-res (free), then OSU requests (cost not stated, ask), then USDA $13 scans for specific 1970s frames.

### Gaps
- Could not confirm which counties OHADP has digitized or whether Adair is included (StoryMap body did not load).
- Did not confirm OSU or OGS scan fees.
- Did not verify specific USDA flight years over Adair County; the Historical Availability catalog must be checked.

## USGS historical topographic maps (Big Round Mountain quad)

### Takeaway
The Big Round Mountain 1:24,000 quad was first published in 1973 (the founding year), and US Topo editions exist for 2010, 2012, 2016, 2018 and 2022. Older 1:125,000 Tahlequah sheets (1898-1905) and 1:250,000 Fort Smith sheets (1946-1978) cover the area at coarse scale. All are free GeoPDFs.

### Cited Findings (queried live from the USGS TNM Access API, Dec 2026)
- Historical 1:24,000 "Big Round Mountain, OK 1973" exists in two scanned versions; ScienceBase metadata gives date ranges 1971-1974 for one and 1973-1983 for the other (suggesting a later reprint/imprint of the same 1973 edition) — [TNM API query](https://tnmaccess.nationalmap.gov/api/v1/products?datasets=Historical%20Topographic%20Maps&bbox=-94.53,35.63,-94.50,35.66&max=50); [ScienceBase item 5a8a4767e4b00f54eb3f94fd](https://www.sciencebase.gov/catalog/item/5a8a4767e4b00f54eb3f94fd); [ScienceBase item 5a8a4767e4b00f54eb3f94f7](https://www.sciencebase.gov/catalog/item/5a8a4767e4b00f54eb3f94f7)
- Direct GeoPDFs: [1973 version A](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/OK/24000/OK_Big%20Round%20Mountain_705429_1973_24000_geo.pdf), [1973 version B](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/OK/24000/OK_Big%20Round%20Mountain_705428_1973_24000_geo.pdf)
- US Topo editions for Big Round Mountain: 2010-01-05, 2012-11-07, 2016-01-11, 2018-12-17, 2022-04-12 — e.g. [2022 US Topo](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/USTopo/PDF/OK/OK_Big_Round_Mountain_20220412_TM_geo.pdf); [2010 US Topo](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/USTopo/PDF/OK/OK_Big_Round_Mountain_20100105_TM_geo.pdf) (from [TNM API](https://tnmaccess.nationalmap.gov/api/v1/products?datasets=US%20Topo%20Current,US%20Topo%20Historical&bbox=-94.52,35.64,-94.51,35.65&max=50))
- Coarser historical sheets covering the site: Tahlequah 1:125,000 (1898, 1901, 1905), Stilwell 1:100,000 (1978), Fort Smith 1:250,000 (1946, 1965, 1967, 1978) — [TNM API query](https://tnmaccess.nationalmap.gov/api/v1/products?datasets=Historical%20Topographic%20Maps&bbox=-94.53,35.63,-94.50,35.66&max=50)
- Third-party viewers exist for the quad (e.g., MyTopo, YellowMaps 35094f5, TopoQuest) — [YellowMaps](https://www.yellowmaps.com/usgs/quad/35094f5.htm)

### Inferences
- The 1973 quad was compiled from aerial photos taken around 1971-72 (typical USGS practice), so it likely shows the land just before or at the founding, a useful "Year Zero" map. Traditional 1:24,000 quads drew individual buildings as black squares, so structures present at compilation should appear; US Topo maps (2009+) generally omit building symbols, so they are weaker for structure counts.
- No intermediate photorevised edition (e.g., 1980s purple revision) turned up in the API results.

### Gaps
- Did not open the GeoPDFs to confirm whether structures are drawn at the site or the aerial photo date in the map collar. Check the collar text ("Topography by photogrammetric methods from aerial photographs taken 19xx").

## Landsat / Sentinel time series and Google Earth Pro

### Takeaway
Landsat TM gives a 30 m-class record from 1982/84 onward in Google Earth Engine, good for detecting clearing of a ~2 km2 area but not buildings. Sentinel-2 (2015+) is sharper. Google Earth Pro historical imagery is the easiest no-code option but was not verified for this site.

### Cited Findings
- Earth Engine Landsat catalog: Landsat 1-5 MSS 1972-1999; Landsat 4 TM 1982-1993; Landsat 5 TM 1984-2012; Landsat 7 ETM+ 1999-2024; Landsat 8 2013-present; Landsat 9 2021-present; Collection 2 surface reflectance products — [Earth Engine Landsat catalog](https://developers.google.com/earth-engine/datasets/catalog/landsat)
- Earth Engine FAQ and Copernicus Browser documentation exist as entry points — [Earth Engine FAQ](https://earthengine.google.com/faq/); [Copernicus Browser docs](https://documentation.dataspace.copernicus.eu/Applications/Browser.html)

### Inferences
- The CDP is ~2.39 km2 (see census section), i.e. roughly 2,600 Landsat 30 m pixels, so a canopy-loss/NDVI time series from 1984-present is feasible; individual buildings will not resolve.
- Landsat MSS (1972-, ~60-80 m) could bracket the 1973 founding, but only very large clearings would show.

### Gaps
- Not verified from fetched pages: Earth Engine's terms (free for noncommercial/research use is the common understanding), Sentinel-2 resolution (10 m is the common figure) and Copernicus Browser pricing (free with registration is the common understanding). Treat these as unconfirmed.
- Google Earth Pro historical imagery dates over the site were not checked.

## Census geography (TIGER/Line, Elohim City CDP)

### Takeaway
Elohim City first appears as a Census Designated Place in the 2020 Census. It is not in the 2010 Census CDP layer. 2020 count: 45 people, 17 housing units.

### Cited Findings
- TIGERweb Census 2020 CDP layer: "Elohim City CDP", GEOID 4023675, GNIS/PLACENS 02806997, land area 2,389,493 m2, water 3,664 m2, centroid +35.6455060 / -94.5151293, rural (UR=R), POP100 = 45, HU100 = 17 — [TIGERweb Census2020 CDP query](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Census2020/MapServer/28/query?where=NAME+LIKE+%27Elohim%25%27&outFields=*&returnGeometry=false&f=json)
- The same query against the TIGERweb Census 2010 CDP layer returns no features — [TIGERweb Census2010 CDP query](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Census2010/MapServer/36/query?where=NAME+LIKE+%27Elohim%25%27&outFields=*&returnGeometry=false&f=json)
- Wikipedia cites 2020: population 45, 17 households; founded 1973; described as a ~400-acre retreat — [Wikipedia: Elohim City](https://en.wikipedia.org/wiki/Elohim_City)
- GNIS-derived feature page for "Elohim City Census Designated Place" (ID 2806997) — [MyTopo GNIS feature](https://geo.mytopo.com/feature/oklahoma/adair/census/2806997/elohim-city-census-designated-place/)

### Inferences
- 2,389,493 m2 is ~590 acres, larger than the ~400 acres usually cited; the CDP boundary is a statistical outline, not a property line, so don't treat it as the compound boundary.
- Pre-2020 population numbers would need block-level tables (aggregate only) inside the 2020 CDP outline; with ~45 people, many small-area tables will be suppressed or noise-injected (2020 differential privacy).
- TIGER/Line CDP shapefile (2020+) can be loaded into GEV/Cesium or QGIS as the outline layer.

### Gaps
- Census API calls without a key returned redirects, so 2000/2010 block-level counts for the area were not retrieved.

## Public land and parcel records

### Takeaway
Adair County parcel data is reachable through commercial aggregators and county assessor links; deed images go through OKCountyRecords. Ownership names should not be published; use parcel geometry and section/township/range only.

### Cited Findings
- OK811 publishes a list of county assessor links for Oklahoma counties — [OK811 County Assessor Links](https://okie811.org/wp-content/uploads/2025/12/County-Assessor-Links-1.pdf)
- Third-party plat maps for Adair County exist (Acres.com) — [Acres.com Adair plat map](https://www.acres.com/plat-map/map/ok/adair)
- OKCountyRecords has an images API documentation page — [OKCountyRecords API](https://okcountyrecords.com/api/v1/documentation/images)
- ODOT publishes a county road map PDF for Adair County — [ODOT Adair County map](https://www.oklahoma.gov/content/dam/ok/en/odot/maps/county-maps/adair.pdf)

### Inferences
- Ethics: parcel viewers show current owner names. For the essay, describe land by legal description (section-township-range) and acreage trends; do not name current owners or residents, and blur/omit parcel labels in screenshots.

### Gaps
- Did not confirm whether Adair County runs its own public GIS viewer, or OKCountyRecords' per-page image prices for Adair County.

## Other: GNIS, FAA charts, Oklahoma Geological Survey maps

### Takeaway
GNIS gives the official feature IDs (CDP 2806997). OGS publishes geologic quadrangle maps (index available). FAA sectional history was not researched in depth.

### Cited Findings
- OGS Oklahoma Geologic Quadrangles series and index map — [OGS OGQ](https://www.ou.edu/ogs/maps/ogq); [OGQ index PDF](https://www.ou.edu/content/dam/ogs/documents/information/OGQ%20Index%20Map.pdf)
- Big Round Mountain (summit) GNIS-based feature page — [TopoQuest place detail](https://topoquest.com/place-detail.php?id=1090125)

### Inferences
- A geologic quad would add terrain context (ridges, creeks) for the 3D model but not change-over-time evidence.

### Gaps
- Not researched: FAA sectional chart archives (historical Kansas City/Dallas-Ft Worth sectionals), whether a private airstrip was ever charted nearby, and whether an OGQ sheet covers Big Round Mountain.
