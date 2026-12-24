set -eu
mkdir -p core
for file in $(awk '{print $2}' native/core.sha256); do
 curl --retry 3 -fsSL "https://raw.githubusercontent.com/h5p/h5p-php-library/8cafe4ddb3c586014152b672908027a61197a6fc/js/${file#core/}" -o "$file"
done
sha256sum -c native/core.sha256
python3 native/build.py
python3 -m http.server 8765 --bind 127.0.0.1 >server.log 2>&1 &
pid=$!
trap 'kill "$pid"' EXIT
python3 -u native/test.py
