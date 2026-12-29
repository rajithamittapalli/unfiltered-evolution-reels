#!/usr/bin/env bash
# Re-downloads the free 3D assets used by scenes/reel02 (they are not stored in this repo).
# Source: the three.js repository, examples folder (tag r170).
#   HDRIs: Poly Haven, CC0.  Hardwood textures: three.js examples.
#   Michelle.glb and Xbot.glb: Mixamo characters. Use them in renders only; do not redistribute the files.
# Usage: scripts/fetch_assets.sh [destination, default assets/3d]
set -euo pipefail
DEST="${1:-assets/3d}"
B=https://raw.githubusercontent.com/mrdoob/three.js/r170/examples
mkdir -p "$DEST/hdri" "$DEST/textures" "$DEST/models"
get() { curl -sS --fail --retry 3 --max-time 180 -o "$2" "$B/$1" && echo "ok  $2"; }
for h in venice_sunset_1k quarry_01_1k; do get "textures/equirectangular/$h.hdr" "$DEST/hdri/$h.hdr"; done
for t in hardwood2_diffuse.jpg hardwood2_bump.jpg hardwood2_roughness.jpg; do get "textures/$t" "$DEST/textures/$t"; done
get models/gltf/Michelle.glb "$DEST/models/Michelle.glb"
get models/gltf/Xbot.glb "$DEST/models/Xbot.glb"
