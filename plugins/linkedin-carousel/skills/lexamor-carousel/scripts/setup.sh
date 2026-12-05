#!/bin/sh
# Run inside an empty work folder before building.
set -e
[ -f package.json ] || echo '{"name":"carousel","version":"1.0.0","private":true}' > package.json
npm install --silent --no-audit --no-fund --legacy-peer-deps react-peeps react@17 react-dom@17 @fontsource/source-serif-4 @fontsource/inter
python3 -c "import playwright" 2>/dev/null || pip install --quiet --break-system-packages playwright
python3 -c "import pypdf" 2>/dev/null || pip install --quiet --break-system-packages pypdf
python3 - <<'PY' || python3 -m playwright install chromium
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    p.chromium.launch().close()
PY
echo ready
