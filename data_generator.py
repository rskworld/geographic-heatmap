"""
Advanced Data Generator for Geographic Heatmaps
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module generates various types of real-world geographic datasets for visualization.
"""

# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Optional, List, Dict


def generate_city_population_data(n_cities: int = 200) -> pd.DataFrame:
    """
    Generate realistic city population data with coordinates.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        n_cities: Number of cities to generate
        
    Returns:
        DataFrame with city data
    """
    np.random.seed(42)
    
    # Real major cities with approximate coordinates
    major_cities = [
        {'name': 'New York', 'lat': 40.7128, 'lon': -74.0060, 'population': 8_336_817},
        {'name': 'Los Angeles', 'lat': 34.0522, 'lon': -118.2437, 'population': 3_979_576},
        {'name': 'Chicago', 'lat': 41.8781, 'lon': -87.6298, 'population': 2_695_598},
        {'name': 'London', 'lat': 51.5074, 'lon': -0.1278, 'population': 9_000_000},
        {'name': 'Paris', 'lat': 48.8566, 'lon': 2.3522, 'population': 2_161_000},
        {'name': 'Tokyo', 'lat': 35.6762, 'lon': 139.6503, 'population': 13_515_271},
        {'name': 'Beijing', 'lat': 39.9042, 'lon': 116.4074, 'population': 21_542_000},
        {'name': 'Mumbai', 'lat': 19.0760, 'lon': 72.8777, 'population': 12_478_447},
        {'name': 'São Paulo', 'lat': -23.5505, 'lon': -46.6333, 'population': 12_325_232},
        {'name': 'Cairo', 'lat': 30.0444, 'lon': 31.2357, 'population': 9_500_000},
    ]
    
    cities_data = []
    
    # Add major cities
    for city in major_cities:
        cities_data.append({
            'city': city['name'],
            'latitude': city['lat'],
            'longitude': city['lon'],
            'population': city['population'],
            'intensity': np.log10(city['population']) * 10,  # Log scale for visualization
            'region': _get_region(city['lat'], city['lon'])
        })
    
    # Generate additional random cities
    for i in range(n_cities - len(major_cities)):
        lat = np.random.uniform(-60, 70)
        lon = np.random.uniform(-180, 180)
        population = np.random.lognormal(10, 1.5)  # Log-normal distribution
        population = min(int(population), 10_000_000)  # Cap at 10M
        
        cities_data.append({
            'city': f'City_{i+1}',
            'latitude': lat,
            'longitude': lon,
            'population': int(population),
            'intensity': np.log10(population) * 10,
            'region': _get_region(lat, lon)
        })
    
    df = pd.DataFrame(cities_data)
    return df


def generate_time_series_data(start_date: str = '2025-01-01',
                             end_date: str = '2025-12-31',
                             n_locations: int = 50) -> pd.DataFrame:
    """
    Generate time-series geographic data with events over time.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)
        n_locations: Number of locations
        
    Returns:
        DataFrame with time-series geographic data
    """
    np.random.seed(42)
    
    start = pd.to_datetime(start_date)
    end = pd.to_datetime(end_date)
    date_range = pd.date_range(start, end, freq='D')
    
    data = []
    
    # Generate locations
    locations = []
    for i in range(n_locations):
        lat = np.random.uniform(-60, 70)
        lon = np.random.uniform(-180, 180)
        base_intensity = np.random.uniform(20, 80)
        locations.append({
            'latitude': lat,
            'longitude': lon,
            'base_intensity': base_intensity,
            'region': _get_region(lat, lon)
        })
    
    # Generate time series for each location
    for location in locations:
        for date in date_range:
            # Add seasonal variation
            day_of_year = date.timetuple().tm_yday
            seasonal_factor = 1 + 0.3 * np.sin(2 * np.pi * day_of_year / 365)
            
            # Add random variation
            random_factor = np.random.uniform(0.8, 1.2)
            
            intensity = location['base_intensity'] * seasonal_factor * random_factor
            
            data.append({
                'date': date,
                'latitude': location['latitude'],
                'longitude': location['longitude'],
                'intensity': intensity,
                'region': location['region']
            })
    
    df = pd.DataFrame(data)
    return df


def generate_event_data(n_events: int = 500,
                       event_types: Optional[List[str]] = None,
                       year: int = 2025) -> pd.DataFrame:
    """
    Generate event-based geographic data (e.g., natural disasters, incidents).
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        n_events: Number of events
        event_types: List of event type names
        year: Year for event dates (default: 2025)
        
    Returns:
        DataFrame with event data
    """
    np.random.seed(42)
    
    if event_types is None:
        event_types = ['Earthquake', 'Flood', 'Wildfire', 'Storm', 'Volcano', 'Tsunami']
    
    events_data = []
    
    # Define high-risk regions for different event types
    risk_regions = {
        'Earthquake': [{'lat': 35.0, 'lon': 139.0, 'radius': 20},  # Japan
                      {'lat': 37.5, 'lon': -122.0, 'radius': 15},  # California
                      {'lat': -6.2, 'lon': 106.8, 'radius': 25}],  # Indonesia
        'Flood': [{'lat': 23.0, 'lon': 90.0, 'radius': 30},  # Bangladesh
                  {'lat': 30.0, 'lon': 31.0, 'radius': 20}],  # Egypt
        'Wildfire': [{'lat': 34.0, 'lon': -118.0, 'radius': 15},  # California
                     {'lat': -25.0, 'lon': 133.0, 'radius': 25}],  # Australia
    }
    
    for i in range(n_events):
        event_type = np.random.choice(event_types)
        
        # Select region based on event type
        if event_type in risk_regions:
            region = np.random.choice(risk_regions[event_type])
            lat = np.random.normal(region['lat'], region['radius'] / 3)
            lon = np.random.normal(region['lon'], region['radius'] / 3)
        else:
            lat = np.random.uniform(-60, 70)
            lon = np.random.uniform(-180, 180)
        
        # Ensure valid coordinates
        lat = np.clip(lat, -90, 90)
        lon = np.clip(lon, -180, 180)
        
        # Generate intensity based on event type
        intensity_map = {
            'Earthquake': np.random.uniform(50, 100),
            'Flood': np.random.uniform(40, 90),
            'Wildfire': np.random.uniform(60, 100),
            'Storm': np.random.uniform(30, 80),
            'Volcano': np.random.uniform(70, 100),
            'Tsunami': np.random.uniform(80, 100)
        }
        
        intensity = intensity_map.get(event_type, np.random.uniform(30, 90))
        
        events_data.append({
            'event_id': f'EVT_{i+1:04d}',
            'event_type': event_type,
            'latitude': lat,
            'longitude': lon,
            'intensity': intensity,
            'region': _get_region(lat, lon),
            'date': pd.to_datetime(f'{year}-01-01') + timedelta(days=np.random.randint(0, 365))
        })
    
    df = pd.DataFrame(events_data)
    return df


def generate_traffic_data(n_points: int = 1000) -> pd.DataFrame:
    """
    Generate traffic/transportation data with congestion levels.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        n_points: Number of data points
        
    Returns:
        DataFrame with traffic data
    """
    np.random.seed(42)
    
    # Major transportation hubs
    hubs = [
        {'name': 'NYC Metro', 'lat': 40.7128, 'lon': -74.0060},
        {'name': 'LA Metro', 'lat': 34.0522, 'lon': -118.2437},
        {'name': 'London Underground', 'lat': 51.5074, 'lon': -0.1278},
        {'name': 'Tokyo Metro', 'lat': 35.6762, 'lon': 139.6503},
        {'name': 'Paris Metro', 'lat': 48.8566, 'lon': 2.3522},
    ]
    
    traffic_data = []
    
    for hub in hubs:
        # Generate points around each hub
        n_hub_points = n_points // len(hubs)
        for i in range(n_hub_points):
            lat = np.random.normal(hub['lat'], 0.5)
            lon = np.random.normal(hub['lon'], 0.5)
            
            # Higher congestion near city centers
            distance = np.sqrt((lat - hub['lat'])**2 + (lon - hub['lon'])**2)
            congestion = 100 - distance * 20
            congestion = np.clip(congestion, 10, 100)
            
            traffic_data.append({
                'location': f"{hub['name']}_Point_{i+1}",
                'latitude': lat,
                'longitude': lon,
                'congestion_level': congestion,
                'intensity': congestion,
                'region': _get_region(lat, lon)
            })
    
    df = pd.DataFrame(traffic_data)
    return df


def _get_region(lat: float, lon: float) -> str:
    """
    Determine region based on coordinates.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    """
    if -180 <= lon < -30:
        if 10 <= lat <= 70:
            return 'North America'
        elif -60 <= lat < 10:
            return 'South America'
    elif -30 <= lon < 60:
        if 35 <= lat <= 70:
            return 'Europe'
        elif -35 <= lat < 35:
            return 'Africa'
    elif 60 <= lon < 180:
        if 10 <= lat <= 70:
            return 'Asia'
        elif -50 <= lat < 10:
            return 'Oceania'
    
    return 'Other'


def generate_all_2025_data() -> Dict[str, pd.DataFrame]:
    """
    Generate all datasets for year 2025.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Returns:
        Dictionary with all generated datasets
    """
    datasets = {}
    
    # Generate city population data
    print("\n1. Generating city population data...")
    df_cities = generate_city_population_data(n_cities=200)
    datasets['cities'] = df_cities
    df_cities.to_csv('data_cities_population.csv', index=False)
    print(f"   ✓ Generated {len(df_cities)} cities")
    print(f"   ✓ Saved to 'data_cities_population.csv'")
    
    # Generate time series data for 2025
    print("\n2. Generating 2025 time series data...")
    df_timeseries = generate_time_series_data(
        start_date='2025-01-01',
        end_date='2025-12-31',
        n_locations=50
    )
    datasets['timeseries'] = df_timeseries
    df_timeseries.to_csv('data_timeseries_2025.csv', index=False)
    print(f"   ✓ Generated {len(df_timeseries)} time series records for 2025")
    print(f"   ✓ Saved to 'data_timeseries_2025.csv'")
    
    # Generate event data for 2025
    print("\n3. Generating 2025 event data...")
    df_events = generate_event_data(n_events=500, year=2025)
    datasets['events'] = df_events
    df_events.to_csv('data_events_2025.csv', index=False)
    print(f"   ✓ Generated {len(df_events)} events for 2025")
    print(f"   ✓ Saved to 'data_events_2025.csv'")
    
    # Generate traffic data
    print("\n4. Generating traffic data...")
    df_traffic = generate_traffic_data(n_points=1000)
    datasets['traffic'] = df_traffic
    df_traffic.to_csv('data_traffic.csv', index=False)
    print(f"   ✓ Generated {len(df_traffic)} traffic points")
    print(f"   ✓ Saved to 'data_traffic.csv'")
    
    return datasets


if __name__ == '__main__':
    # Author: RSK World
    # Website: https://rskworld.in
    # Email: help@rskworld.in
    # Phone: +91 93305 39277
    
    print("="*60)
    print("Generating 2025 Geographic Datasets")
    print("Author: RSK World")
    print("="*60)
    
    # Generate all 2025 datasets
    datasets = generate_all_2025_data()
    
    print("\n" + "="*60)
    print("All 2025 datasets generated successfully!")
    print("="*60)
    print("\nGenerated files:")
    print("  - data_cities_population.csv")
    print("  - data_timeseries_2025.csv")
    print("  - data_events_2025.csv")
    print("  - data_traffic.csv")
    print("="*60)

