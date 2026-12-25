#!/bin/bash
# Pictures the nature films read (light maps, Earth, Moon). Packages are only unpacked and read, never run.
#   @pmndrs/assets 1.7.0 (CC0)   light maps from Poly Haven
#   astraeus 0.15.1 (MIT)        NASA Blue Marble July, NASA LROC Moon (public domain pictures)
#   three-globe 2.45.7 (MIT)     Earth water mask and relief (made from NASA data)
set -e
S=${SHORTS:-$HOME/shorts}; mkdir -p "$S/hdri" "$S/tex"; T=$(mktemp -d); cd "$T"
get() { mkdir "$1" && (cd "$1" && npm pack "$2" --ignore-scripts --silent >/dev/null && tar xzf ./*.tgz --no-same-owner); }
get a @pmndrs/assets@1.7.0; get b astraeus@0.15.1; get c three-globe@2.45.7
python3 -I - "$T/a/package/hdri" "$S/hdri" <<'P'
import base64,glob,os,re,sys
for f in glob.glob(sys.argv[1]+'/*.exr.js'):
    m=re.search(r'base64,([A-Za-z0-9+/=]+)',open(f).read());open(os.path.join(sys.argv[2],os.path.basename(f)[:-3]),'wb').write(base64.b64decode(m[1]))
P
cp b/package/src/assets/textures/{earth-bmng-july-4k,moon-lroc-2k}.jpg "$S/tex/"; cp c/package/example/img/earth-{topology,water}.png "$S/tex/"; ls "$S/hdri" | wc -l
