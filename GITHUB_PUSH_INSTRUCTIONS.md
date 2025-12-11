# GitHub Push Instructions

<!--
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
-->

## Quick Push Commands

The project has been committed locally. To push to GitHub, run:

### For Windows (PowerShell):
```powershell
.\push_to_github.ps1
```

### For Linux/Mac (Bash):
```bash
chmod +x push_to_github.sh
./push_to_github.sh
```

### Manual Commands:

```bash
# Push to GitHub
git push -u origin main

# Create and push tag
git tag -a v1.0.0 -m "Release v1.0.0 - Initial release"
git push origin v1.0.0
```

## Creating a GitHub Release

After pushing the tag, create a release on GitHub:

1. Go to: https://github.com/rskworld/geographic-heatmap/releases/new
2. **Tag**: Select `v1.0.0` (or create from existing tag)
3. **Title**: `Release v1.0.0 - Geographic Heatmap with Plotly`
4. **Description**: Copy content from `RELEASE_NOTES_v1.0.0.md`
5. Click **"Publish release"**

## Release Notes Content

The release notes are in `RELEASE_NOTES_v1.0.0.md`. Copy the entire content to the GitHub release description.

## Troubleshooting

### If push fails due to authentication:
```bash
# Use GitHub CLI (if installed)
gh auth login

# Or use personal access token
git remote set-url origin https://YOUR_TOKEN@github.com/rskworld/geographic-heatmap.git
```

### If tag already exists:
```bash
# Delete local tag
git tag -d v1.0.0

# Delete remote tag
git push origin :refs/tags/v1.0.0

# Recreate tag
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0
```

---

**Author: RSK World**
- Website: https://rskworld.in
- Email: help@rskworld.in
- Phone: +91 93305 39277

