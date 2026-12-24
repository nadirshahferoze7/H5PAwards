set -eu
mkdir -p core
for file in $(awk '{print $2}' site-edition/test/core.sha256); do
 curl --retry 3 -fsSL "https://raw.githubusercontent.com/h5p/h5p-php-library/8cafe4ddb3c586014152b672908027a61197a6fc/js/${file#core/}" -o "$file"
done
sha256sum -c site-edition/test/core.sha256
unzip -oq dist/downloads/Patient_Journey_Site_Edition.h5p -d test
cp site-edition/test/check.html .
python3 -m http.server 8765 --bind 127.0.0.1 >server.log 2>&1 &
pid=$!
trap 'kill "$pid"' EXIT
python3 -u site-edition/test/qa.py
