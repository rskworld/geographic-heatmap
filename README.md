# Geographic Heatmap with Plotly

<!--
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
-->

This project creates geographic heatmaps using Plotly to visualize data density and distribution across regions. It includes interactive zoom, hover tooltips, and color-coded intensity maps. Perfect for visualizing geographic patterns and regional data.

## Features

- **Interactive geographic heatmaps** - Explore data with zoom and pan functionality
- **Color-coded intensity visualization** - Visual representation of data density
- **Zoom and pan functionality** - Navigate through different regions seamlessly
- **Hover tooltips with data** - Get detailed information on hover
- **Multiple geographic projections** - Compare different map projections side by side

## Technologies

### Core Technologies
- Python
- Plotly
- GeoPandas
- Pandas
- NumPy
- Jupyter Notebook

### Advanced Features
- scikit-learn (for clustering)
- scipy (for contour maps and interpolation)
- kaleido (for image export)

## Installation

1. Clone or download this repository

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Using Jupyter Notebook

1. Open `geographic_heatmap.ipynb` in Jupyter Notebook
2. Run all cells to generate the visualizations
3. The notebook will create several HTML files with different heatmap visualizations

### Using Python Scripts

#### Generate Sample Data

```python
from data_processor import generate_sample_data

# Generate sample data
df = generate_sample_data(n_points=1000)
df.to_csv('sample_geographic_data.csv', index=False)
```

#### Create Visualizations

```python
from visualizer import (
    create_density_heatmap,
    create_scatter_heatmap,
    create_regional_heatmap,
    create_projection_comparison
)
import pandas as pd

# Load your data
df = pd.read_csv('sample_geographic_data.csv')

# Create density heatmap
create_density_heatmap(df, output_file='heatmap_density.html')

# Create scatter heatmap
create_scatter_heatmap(df, output_file='heatmap_scatter.html')

# Create regional heatmap
create_regional_heatmap(df, output_file='heatmap_regional.html')

# Create projections comparison
create_projection_comparison(df, output_file='heatmap_projections.html')
```

#### Run Complete Example

```bash
python visualizer.py
```

This will generate all basic visualizations automatically.

#### Generate Advanced Datasets

```python
from data_generator import (
    generate_city_population_data,
    generate_time_series_data,
    generate_event_data,
    generate_traffic_data
)

# Generate city population data
df_cities = generate_city_population_data(n_cities=200)
df_cities.to_csv('data_cities_population.csv', index=False)

# Generate time series data
df_timeseries = generate_time_series_data(n_locations=50)
df_timeseries.to_csv('data_timeseries.csv', index=False)

# Generate event data
df_events = generate_event_data(n_events=500)
df_events.to_csv('data_events.csv', index=False)

# Generate traffic data
df_traffic = generate_traffic_data(n_points=1000)
df_traffic.to_csv('data_traffic.csv', index=False)
```

#### Use Advanced Features

```python
from advanced_features import (
    create_3d_heatmap,
    create_animated_heatmap,
    create_clustered_heatmap,
    create_hotspot_heatmap,
    create_contour_heatmap,
    detect_hotspots
)

# Create 3D heatmap
create_3d_heatmap(df, output_file='heatmap_3d.html')

# Create animated heatmap (requires time column)
create_animated_heatmap(df, time_col='date', output_file='heatmap_animated.html')

# Create clustered heatmap
fig, df_clustered = create_clustered_heatmap(df, n_clusters=5)

# Detect and visualize hotspots
df_hotspots = detect_hotspots(df, threshold_percentile=90)
create_hotspot_heatmap(df, output_file='heatmap_hotspots.html')

# Create contour heatmap
create_contour_heatmap(df, output_file='heatmap_contour.html')
```

#### Run Data Generator

```bash
python data_generator.py
```

This will generate multiple sample datasets for different use cases.

## Project Structure

```
geographic-heatmap/
├── geographic_heatmap.ipynb          # Main Jupyter notebook
├── advanced_features_demo.ipynb       # Advanced features demonstration
├── data_processor.py                  # Data processing utilities
├── data_generator.py                  # Advanced data generators
├── visualizer.py                      # Basic visualization functions
├── advanced_features.py               # Advanced visualization features
├── example.py                         # Example script
├── check_project.py                   # Project verification script
├── verify_2025_data.py                # 2025 data verification
├── setup.py                           # Package setup script
├── requirements.txt                   # Python dependencies
├── README.md                          # This file
├── LICENSE                            # MIT License
├── CONTRIBUTING.md                    # Contribution guidelines
├── CHANGELOG.md                       # Project changelog
├── .gitignore                         # Git ignore rules
├── .gitattributes                     # Git attributes
├── index.html                         # Demo page
├── data/                              # Data directory
│   └── README.md                      # Data documentation
├── images/                             # Images directory
├── outputs/                           # Output directory
├── sample_geographic_data.csv         # Sample data (generated)
├── data_*.csv                         # Generated datasets
└── *.html                             # Generated HTML visualizations
```

## Visualization Types

### 1. Density Heatmap
Shows data density using a color-coded heatmap overlay on a map. Higher intensity areas are shown in brighter colors.

### 2. Scatter Heatmap
Displays individual data points with size and color based on intensity values. Each point is interactive with hover tooltips.

### 3. Regional Heatmap
Groups data by regions and visualizes them with different colors. Useful for comparing regional distributions.

### 4. Projections Comparison
Shows the same data using four different map projections:
- Mercator
- Natural Earth
- Orthographic
- Equirectangular

### 5. 3D Heatmap
Three-dimensional visualization with intensity as the Z-axis, allowing you to see geographic patterns in 3D space.

### 6. Animated Heatmap
Time-based animations showing how geographic data changes over time. Perfect for temporal analysis.

### 7. Clustered Heatmap
Machine learning-based clustering (KMeans or DBSCAN) to identify geographic clusters in your data.

### 8. Hotspot Detection
Automatic detection and highlighting of high-intensity areas (hotspots) in your geographic data.

### 9. Contour Heatmap
Contour lines showing intensity levels, similar to topographic maps but for data density.

## Data Format

Your data should be in CSV format with the following columns:

- `latitude`: Latitude values (-90 to 90)
- `longitude`: Longitude values (-180 to 180)
- `intensity`: Intensity/density values (numeric)
- `region`: Region name (optional, for regional visualizations)

Example:

```csv
latitude,longitude,intensity,region
40.7128,-74.0060,85.5,North America
51.5074,-0.1278,72.3,Europe
35.6762,139.6503,91.2,Asia
```

## Customization

### Change Color Scales

```python
# Available color scales: Viridis, Plasma, Inferno, Cividis, etc.
create_density_heatmap(df, colorscale='Plasma')
```

### Adjust Density Radius

```python
# Larger radius = smoother heatmap
create_density_heatmap(df, radius=30)
```

### Change Map Style

```python
# Available styles: open-street-map, carto-positron, carto-darkmatter, etc.
create_density_heatmap(df, mapbox_style='carto-positron')
```

### Export to Image

```python
from advanced_features import export_to_image

# Create a figure
fig = create_density_heatmap(df)

# Export as PNG
export_to_image(fig, 'heatmap.png', format='png', width=1920, height=1080)

# Export as PDF
export_to_image(fig, 'heatmap.pdf', format='pdf')
```

Note: Image export requires `kaleido`. Install with: `pip install kaleido`

## Output Files

### Basic Visualizations
- `geographic_heatmap_density.html` - Density heatmap visualization
- `geographic_heatmap_scatter.html` - Scatter plot heatmap
- `geographic_heatmap_regional.html` - Regional distribution heatmap
- `geographic_heatmap_projections.html` - Multiple projections comparison

### Advanced Visualizations
- `geographic_heatmap_3d.html` - 3D geographic heatmap
- `geographic_heatmap_animated.html` - Animated time-series heatmap
- `geographic_heatmap_clustered.html` - Clustered data visualization
- `geographic_heatmap_hotspots.html` - Hotspot detection visualization
- `geographic_heatmap_contour.html` - Contour map visualization
- `geographic_heatmap_events.html` - Event-based heatmap

### Generated Datasets
- `sample_geographic_data.csv` - Basic sample data
- `data_cities_population.csv` - City population data (200 cities)
- `data_timeseries_2025.csv` - Time series geographic data for 2025 (18,250 records)
- `data_events_2025.csv` - Event-based data for 2025 (500 events)
- `data_traffic.csv` - Traffic/congestion data (1,000 points)

All HTML files are interactive and can be opened in any web browser.

## Author

**RSK World**
- Website: https://rskworld.in
- Email: help@rskworld.in
- Phone: +91 93305 39277

## License

This project is provided as-is for educational and demonstration purposes.

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## Support

For questions or support, please contact:
- Email: help@rskworld.in
- Website: https://rskworld.in

