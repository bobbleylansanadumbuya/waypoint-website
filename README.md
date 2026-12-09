# WAYPOINT website

Leadership and parenting practice site for Dr. Ann Marie Smith (WAYPOINT and ParentPoint).

- `build/build.py` builds the site: the redesigned pages are written from it, and the Journal, Field Guide and articles are restyled from `source-v3/`.
- `public/` is the built site (used for the Claude preview link).
- `publish.sh` rebuilds and publishes to https://waypointwebsite.teckit.workers.dev/ (Cloudflare Worker `waypointwebsite`).

The site is kept out of search engines (`X-Robots-Tag: noindex` and `robots.txt`) until launch.
