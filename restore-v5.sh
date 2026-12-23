#!/bin/sh
set -eu
cd "$(dirname "$0")"
file=Patient_Journey_4_Acts_v5.h5p
out=dist/downloads/$file
verify() {
  if command -v sha256sum >/dev/null; then
    hash=$(sha256sum "$1")
  else
    hash=$(shasum -a 256 "$1")
  fi
  [ "${hash%% *}" = 02d9be25b76278163202f07492623fec6b3edc50d8e098575da008d1d3d9e3f0 ] ||
    { echo "Unexpected digest for $1. Extract a clean copy and retry." >&2; exit 1; }
}
if [ ! -e "$out" ]; then
  tmp=$(mktemp "$out.XXXXXX")
  trap 'rm -f "$tmp"' EXIT
  cat "recovery/$file.001" "recovery/$file.002" > "$tmp"
  verify "$tmp"
  mv "$tmp" "$out"
fi
verify "$out"
echo "Verified $out"
