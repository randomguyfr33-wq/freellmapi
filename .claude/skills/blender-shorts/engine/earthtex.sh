#!/bin/bash
# Earth pictures (NASA Visible Earth, public domain) from the three-globe npm package; files are only read, nothing is run.
set -e
T=${SHORTS:-$HOME/shorts}; mkdir -p "$T/dl" "$T/tex"; cd "$T/dl"; [ -f three-globe-2.45.7.tgz ] || npm pack three-globe@2.45.7 --ignore-scripts --silent >/dev/null
mkdir -p tg; tar xzf three-globe-2.45.7.tgz -C tg --no-same-owner; E=tg/package/example
cp $E/img/earth-blue-marble.jpg "$T/tex/earth_day.jpg"; cp $E/img/earth-night.jpg "$T/tex/earth_night.jpg"; cp $E/img/earth-water.png "$T/tex/earth_water.png"; cp $E/img/earth-topology.png "$T/tex/earth_topo.png"; cp $E/clouds/clouds.png "$T/tex/earth_clouds.png"
