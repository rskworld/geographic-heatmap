# Push Project to GitHub with Tag and Release
# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Pushing Geographic Heatmap to GitHub" -ForegroundColor Cyan
Write-Host "Author: RSK World" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check if git is initialized
if (-not (Test-Path ".git")) {
    Write-Host "Initializing git repository..." -ForegroundColor Yellow
    git init
    git config user.name "RSK World"
    git config user.email "help@rskworld.in"
}

# Add all files
Write-Host "Adding all files..." -ForegroundColor Yellow
git add .

# Commit
Write-Host "Committing changes..." -ForegroundColor Yellow
$commitMessage = @"
Initial commit: Geographic Heatmap with Plotly v1.0.0

Features:
- Interactive geographic heatmaps (density, scatter, regional, projections)
- Advanced features (3D visualization, clustering, hotspot detection)
- Time-series animated heatmaps for 2025 data
- Data generators for cities, events, traffic, and time-series
- Complete documentation and examples

Author: RSK World
Website: https://rskworld.in
"@

git commit -m $commitMessage

# Set branch to main
Write-Host "Setting branch to main..." -ForegroundColor Yellow
git branch -M main

# Add remote (if not exists)
$remotes = git remote
if ($remotes -notcontains "origin") {
    Write-Host "Adding remote repository..." -ForegroundColor Yellow
    git remote add origin https://github.com/rskworld/geographic-heatmap.git
}

# Push to GitHub
Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
git push -u origin main

# Create and push tag
Write-Host "Creating tag v1.0.0..." -ForegroundColor Yellow
$tagMessage = @"
Release v1.0.0 - Initial release of Geographic Heatmap with Plotly

Features:
- 9 visualization types
- Advanced features (3D, clustering, hotspots)
- 2025 data support
- Complete documentation

See RELEASE_NOTES_v1.0.0.md for details.
"@

git tag -a v1.0.0 -m $tagMessage

Write-Host "Pushing tag to GitHub..." -ForegroundColor Yellow
git push origin v1.0.0

Write-Host ""
Write-Host "==========================================" -ForegroundColor Green
Write-Host "✅ Successfully pushed to GitHub!" -ForegroundColor Green
Write-Host "Repository: https://github.com/rskworld/geographic-heatmap" -ForegroundColor Cyan
Write-Host "Tag: v1.0.0" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Go to https://github.com/rskworld/geographic-heatmap/releases/new" -ForegroundColor White
Write-Host "2. Select tag: v1.0.0" -ForegroundColor White
Write-Host "3. Title: Release v1.0.0 - Geographic Heatmap with Plotly" -ForegroundColor White
Write-Host "4. Copy content from RELEASE_NOTES_v1.0.0.md" -ForegroundColor White
Write-Host "5. Publish release" -ForegroundColor White
Write-Host "==========================================" -ForegroundColor Green

