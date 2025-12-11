#!/bin/bash
# Push Project to GitHub with Tag and Release
# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

echo "=========================================="
echo "Pushing Geographic Heatmap to GitHub"
echo "Author: RSK World"
echo "=========================================="
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init
    git config user.name "RSK World"
    git config user.email "help@rskworld.in"
fi

# Add all files
echo "Adding all files..."
git add .

# Commit
echo "Committing changes..."
git commit -m "Initial commit: Geographic Heatmap with Plotly v1.0.0

Features:
- Interactive geographic heatmaps (density, scatter, regional, projections)
- Advanced features (3D visualization, clustering, hotspot detection)
- Time-series animated heatmaps for 2025 data
- Data generators for cities, events, traffic, and time-series
- Complete documentation and examples

Author: RSK World
Website: https://rskworld.in"

# Set branch to main
echo "Setting branch to main..."
git branch -M main

# Add remote (if not exists)
if ! git remote | grep -q origin; then
    echo "Adding remote repository..."
    git remote add origin https://github.com/rskworld/geographic-heatmap.git
fi

# Push to GitHub
echo "Pushing to GitHub..."
git push -u origin main

# Create and push tag
echo "Creating tag v1.0.0..."
git tag -a v1.0.0 -m "Release v1.0.0 - Initial release of Geographic Heatmap with Plotly

Features:
- 9 visualization types
- Advanced features (3D, clustering, hotspots)
- 2025 data support
- Complete documentation

See RELEASE_NOTES_v1.0.0.md for details."

echo "Pushing tag to GitHub..."
git push origin v1.0.0

echo ""
echo "=========================================="
echo "✅ Successfully pushed to GitHub!"
echo "Repository: https://github.com/rskworld/geographic-heatmap"
echo "Tag: v1.0.0"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Go to https://github.com/rskworld/geographic-heatmap/releases/new"
echo "2. Select tag: v1.0.0"
echo "3. Title: Release v1.0.0 - Geographic Heatmap with Plotly"
echo "4. Copy content from RELEASE_NOTES_v1.0.0.md"
echo "5. Publish release"
echo "=========================================="

