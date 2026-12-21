# Maintaining the profile

Run these commands from the repository root with Python 3.10+.

- `python scripts/generate-assets.py` rebuilds the header, typing animation, badge and footer. The wave images have static alternatives for reduced motion.
- `python scripts/activity.py` uses the signed-in GitHub CLI to read the contribution calendar. Run this locally only with an account that can see public activity alone to avoid publishing private totals.
- `python scripts/validate-readme.py` checks the image paths, SVG XML, asset budget and section counts.

[Refresh GitHub activity](../../actions/workflows/activity.yml) runs daily at 01:23 UTC and supports manual runs. It uses the built-in repository token and actions/checkout v7.0.1 pinned to its commit. Only the two calendar files are staged. A failed query leaves the existing images in place. The scan highlights weeks without changing contribution counts. The last tile in the stats row shows the most contributions on one day.

The GitHub badge is the only verified public contact. Add email, LinkedIn and LeetCode badges once the owner confirms public links. Keep future study topics under the roadmap and add icons when projects use those technologies.
`python scripts/roadmap.py` rebuilds the desktop and mobile learning timelines from the local Devicon files. Edit the curriculum in README.md.
