# Data Directory

<!--
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
-->

This directory contains generated datasets for the Geographic Heatmap project.

## Datasets

### City Population Data
- **File**: `../data_cities_population.csv`
- **Description**: Population data for 200 cities worldwide
- **Columns**: city, latitude, longitude, population, intensity, region
- **Use Case**: City population visualization, urban heatmaps

### Time Series Data (2025)
- **File**: `../data_timeseries_2025.csv`
- **Description**: Daily time series data for 50 locations throughout 2025
- **Columns**: date, latitude, longitude, intensity, region
- **Use Case**: Animated heatmaps, temporal analysis, seasonal patterns

### Event Data (2025)
- **File**: `../data_events_2025.csv`
- **Description**: Natural disaster and event data for 2025
- **Columns**: event_id, event_type, latitude, longitude, intensity, region, date
- **Event Types**: Earthquake, Flood, Wildfire, Storm, Volcano, Tsunami
- **Use Case**: Event mapping, disaster analysis, hotspot detection

### Traffic Data
- **File**: `../data_traffic.csv`
- **Description**: Traffic congestion data around major transportation hubs
- **Columns**: location, latitude, longitude, congestion_level, intensity, region
- **Use Case**: Traffic analysis, congestion mapping, transportation planning

## Generating New Data

To generate new datasets, run:

```bash
python data_generator.py
```

This will create all datasets with 2025 data by default.

## Data Format

All datasets follow a common format:
- **latitude**: Latitude values (-90 to 90)
- **longitude**: Longitude values (-180 to 180)
- **intensity**: Numeric intensity/density values
- **region**: Geographic region classification

---

**Author: RSK World**
- Website: https://rskworld.in
- Email: help@rskworld.in
- Phone: +91 93305 39277

