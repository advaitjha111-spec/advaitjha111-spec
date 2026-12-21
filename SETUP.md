# Maintaining the profile

Run these commands from the repository root with Python 3.10+.

- `python scripts/generate-assets.py` rebuilds the header, typing animation, badge and footer. The wave images have static alternatives for reduced motion.
- `python scripts/activity.py` uses the signed-in GitHub CLI to read the contribution calendar. Run this locally only with an account that can see public activity alone to avoid publishing private totals.
- `python scripts/validate-readme.py` checks the image paths, SVG XML, asset budget and section counts.

[Refresh GitHub activity](../../actions/workflows/activity.yml) runs daily at 01:23 UTC and supports manual runs. It uses the built-in repository token and actions/checkout v7.0.1 pinned to its commit. The two themed arcade calendars are staged in both themes. A failed query leaves the existing images in place. The pixel robot visits active days in order. Reduced motion keeps the complete calendar visible. Totals and streaks cover the public contribution calendar since account creation. The heatmap covers the past year. A streak ending yesterday stays current until today ends.

## Social links

In README.md, replace the four YOUR_HANDLE values with your public details. On each badge line remove the two pairs of HTML comment markers around the opening and closing anchor tags to enable the link. Leave the image tag in place.
