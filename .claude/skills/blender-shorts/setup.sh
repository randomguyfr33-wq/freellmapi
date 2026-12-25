#!/bin/bash
# One-time setup, about 3 minutes: ~/shorts gets Blender (bpy), the CC0 people, the word-timing model and the prop art.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); export SHORTS=${SHORTS:-$HOME/shorts}; mkdir -p "$SHORTS"/{data,tex,films}; cd "$SHORTS"
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing"; exit 1; }
[ -x venv/bin/python ] || python3 -m venv venv
venv/bin/pip install -q --disable-pip-version-check bpy==5.3.1 numpy scipy pillow soundfile praat-parselmouth sherpa-onnx &
(cd data; [ -d package/assets ] || { npm pack ara3d-data@1.4.0 --ignore-scripts --silent >/dev/null; tar xzf ara3d-data-1.4.0.tgz --no-same-owner; }) &
P=sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8; M="$HERE/../../kit/models"
(mkdir -p "$M"; cd "$M"; [ -d $P ] || curl -sfL "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$P.tar.bz2" | tar xj) &
for j in $(jobs -p); do wait "$j"; done
venv/bin/python "$HERE/engine/art.py"
venv/bin/python "$HERE/engine/spacetex.py"
bash "$HERE/engine/earthtex.sh"
venv/bin/python "$HERE/engine/smoketex.py"
venv/bin/python -c "import bpy,parselmouth,sherpa_onnx,scipy;print('ready: Blender',bpy.app.version_string)"
