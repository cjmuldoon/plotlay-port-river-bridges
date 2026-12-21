#!/bin/bash
# Fetch OpenStreetMap bridges and water round the Port River from Overpass, with backoff (public servers are often busy).
cd "$(dirname "$0")/.."
Q1='[out:json][timeout:120];(way["bridge"]["bridge"!="no"]["bridge"!="boardwalk"](-34.87,138.47,-34.76,138.53);way["man_made"="bridge"](-34.87,138.47,-34.76,138.53););out tags geom;'
Q2='[out:json][timeout:180];(way["natural"="water"](-34.87,138.47,-34.76,138.53);relation["natural"="water"](-34.87,138.47,-34.76,138.53);way["waterway"](-34.87,138.47,-34.76,138.53););out tags geom;'
for pair in "osm_bridges.json|$Q1" "osm_water.json|$Q2"; do
  f=${pair%%|*}; q=${pair#*|}; w=20
  for i in 1 2 3 4 5 6 7 8; do
    for u in https://overpass-api.de/api/interpreter https://overpass.kumi.systems/api/interpreter; do
      curl -s -m 200 -A "Plotlay showcase builder" --data-urlencode "data=$q" $u -o raw/$f.tmp
      if python3 -c "import json,sys;json.load(open('raw/$f.tmp'))" 2>/dev/null; then mv raw/$f.tmp raw/$f; echo ok $f; break 2; fi
    done
    sleep $w; w=$((w*2))
  done
done
