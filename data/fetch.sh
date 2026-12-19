#!/usr/bin/env bash
# Downloads the public source data for the viewer into data/raw/ (git-ignored).
# Needs curl and python3. Works in Git Bash on Windows.
#
#   bash data/fetch.sh          # elevation + topo maps (~325 MB)
#   bash data/fetch.sh --naip   # also the 2023 NAIP photo (~2 GB)
#
# Not scriptable: the 1990s DOQQ and older aerials need a free USGS EarthExplorer
# login (earthexplorer.usgs.gov). Search near 35.6455, -94.5151 and save them to data/raw/.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p raw && cd raw

get() { # url filename
  if [ -s "$2" ]; then echo "have $2"; else echo "get  $2"; curl -fL --retry 3 -o "$2.part" "$1" && mv "$2.part" "$2"; fi
}

LIDAR=https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/1m/Projects
TOPO=https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps

# USGS 1 m bare-earth elevation, tile x36y395 (holds the census reference point)
get "$LIDAR/OK_Statewide_D22/TIFF/USGS_1M_15_x36y395_OK_Statewide_D22.tif" dem_2023_x36y395.tif
get "$LIDAR/OK_North_Corridor_B4_2017/TIFF/USGS_one_meter_x36y395_OK_North_Corridor_B4_2017.tif" dem_2016_x36y395.tif

# Big Round Mountain 1:24,000 topo: first edition (1973, two scans) and current
get "$TOPO/HistoricalTopo/PDF/OK/24000/OK_Big%20Round%20Mountain_705428_1973_24000_geo.pdf" topo_1973_a.pdf
get "$TOPO/HistoricalTopo/PDF/OK/24000/OK_Big%20Round%20Mountain_705429_1973_24000_geo.pdf" topo_1973_b.pdf
get "$TOPO/USTopo/PDF/OK/OK_Big_Round_Mountain_20220412_TM_geo.pdf" topo_2022.pdf

if [ "${1:-}" = "--naip" ]; then
  # NAIP 2023, 0.3 m, quarter-quad 3509420 SE, via Microsoft Planetary Computer
  HREF=$(curl -fsS -X POST https://planetarycomputer.microsoft.com/api/stac/v1/search \
    -H 'Content-Type: application/json' \
    -d '{"collections":["naip"],"intersects":{"type":"Point","coordinates":[-94.5151,35.6455]},"datetime":"2023-01-01/2023-12-31","limit":1}' \
    | python3 -c "import sys,json; print(json.load(sys.stdin)['features'][0]['assets']['image']['href'])")
  SIGNED=$(curl -fsS "https://planetarycomputer.microsoft.com/api/sas/v1/sign?href=$HREF" \
    | python3 -c "import sys,json; print(json.load(sys.stdin)['href'])")
  get "$SIGNED" naip_2023_3509420_se.tif
fi

echo "Done. Files are in data/raw/."
