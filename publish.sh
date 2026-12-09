#!/bin/bash
# Rebuild the site and publish it to https://waypointwebsite.teckit.workers.dev/
# The Cloudflare token is added by the session's network proxy; the value below is only a placeholder.
set -e
cd "$(dirname "$0")"
python3 build/build.py
CLOUDFLARE_API_TOKEN=proxy-injected CLOUDFLARE_ACCOUNT_ID=$(cat .cf-account) npx wrangler deploy
