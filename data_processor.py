"""
Geographic Heatmap Data Processor
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module provides utilities for processing geographic data for heatmap visualization.
"""

# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

import pandas as pd
import numpy as np
from typing import Tuple, Optional


class GeographicDataProcessor:
    """
    Processor class for geographic data preparation and manipulation.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    """
    
    def __init__(self):
        """Initialize the GeographicDataProcessor."""
        pass
    
    def load_data(self, filepath: str) -> pd.DataFrame:
        """
        Load geographic data from CSV file.
        
        Args:
            filepath: Path to the CSV file
            
        Returns:
            DataFrame with geographic data
        """
        return pd.read_csv(filepath)
    
    def validate_coordinates(self, df: pd.DataFrame, 
                           lat_col: str = 'latitude', 
                           lon_col: str = 'longitude') -> pd.DataFrame:
        """
        Validate and filter geographic coordinates.
        
        Args:
            df: DataFrame with geographic data
            lat_col: Name of latitude column
            lon_col: Name of longitude column
            
        Returns:
            DataFrame with valid coordinates only
        """
        # Filter valid latitude (-90 to 90)
        df = df[(df[lat_col] >= -90) & (df[lat_col] <= 90)]
        
        # Filter valid longitude (-180 to 180)
        df = df[(df[lon_col] >= -180) & (df[lon_col] <= 180)]
        
        # Remove NaN values
        df = df.dropna(subset=[lat_col, lon_col])
        
        return df
    
    def calculate_density(self, df: pd.DataFrame, 
                        lat_col: str = 'latitude',
                        lon_col: str = 'longitude',
                        intensity_col: Optional[str] = None) -> pd.DataFrame:
        """
        Calculate density values for geographic points.
        
        Args:
            df: DataFrame with geographic data
            lat_col: Name of latitude column
            lon_col: Name of longitude column
            intensity_col: Optional column name for intensity values
            
        Returns:
            DataFrame with added density column
        """
        df = df.copy()
        
        if intensity_col is None:
            # Calculate density based on point proximity
            try:
                from scipy.spatial.distance import cdist
                
                coords = df[[lat_col, lon_col]].values
                distances = cdist(coords, coords)
                
                # Density is inverse of average distance to nearest neighbors
                k = min(10, len(df) - 1)
                nearest_distances = np.partition(distances, k, axis=1)[:, :k+1]
                df['density'] = 1 / (nearest_distances.mean(axis=1) + 1e-6)
            except ImportError:
                # Fallback: use simple distance calculation
                coords = df[[lat_col, lon_col]].values
                # Simple density based on point count in nearby area
                df['density'] = 1.0  # Default density
        else:
            df['density'] = df[intensity_col]
        
        return df
    
    def aggregate_by_region(self, df: pd.DataFrame,
                           lat_col: str = 'latitude',
                           lon_col: str = 'longitude',
                           intensity_col: str = 'intensity',
                           grid_size: float = 5.0) -> pd.DataFrame:
        """
        Aggregate data points into grid regions.
        
        Args:
            df: DataFrame with geographic data
            lat_col: Name of latitude column
            lon_col: Name of longitude column
            intensity_col: Name of intensity column
            grid_size: Size of grid cells in degrees
            
        Returns:
            Aggregated DataFrame with grid regions
        """
        df = df.copy()
        
        # Create grid cells
        df['lat_grid'] = (df[lat_col] / grid_size).round() * grid_size
        df['lon_grid'] = (df[lon_col] / grid_size).round() * grid_size
        
        # Aggregate by grid
        aggregated = df.groupby(['lat_grid', 'lon_grid']).agg({
            intensity_col: ['mean', 'sum', 'count'],
            lat_col: 'first',
            lon_col: 'first'
        }).reset_index()
        
        aggregated.columns = ['lat_grid', 'lon_grid', 'avg_intensity', 
                             'total_intensity', 'point_count', 'latitude', 'longitude']
        
        return aggregated


def generate_sample_data(n_points: int = 1000, 
                         seed: int = 42) -> pd.DataFrame:
    """
    Generate sample geographic data for demonstration.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        n_points: Number of data points to generate
        seed: Random seed for reproducibility
        
    Returns:
        DataFrame with sample geographic data
    """
    np.random.seed(seed)
    
    # Generate clusters in different regions
    regions = {
        'North America': {'lat': 40.0, 'lon': -100.0, 'lat_std': 5, 'lon_std': 10},
        'Europe': {'lat': 50.0, 'lon': 10.0, 'lat_std': 5, 'lon_std': 10},
        'Asia': {'lat': 30.0, 'lon': 100.0, 'lat_std': 8, 'lon_std': 15},
        'South America': {'lat': -20.0, 'lon': -60.0, 'lat_std': 8, 'lon_std': 10},
        'Africa': {'lat': 0.0, 'lon': 20.0, 'lat_std': 10, 'lon_std': 15}
    }
    
    data_points = []
    points_per_region = n_points // len(regions)
    
    for region, params in regions.items():
        lat = np.random.normal(params['lat'], params['lat_std'], points_per_region)
        lon = np.random.normal(params['lon'], params['lon_std'], points_per_region)
        intensity = np.random.uniform(20, 100, points_per_region)
        
        for i in range(points_per_region):
            data_points.append({
                'latitude': lat[i],
                'longitude': lon[i],
                'intensity': intensity[i],
                'region': region
            })
    
    df = pd.DataFrame(data_points)
    
    # Validate coordinates
    processor = GeographicDataProcessor()
    df = processor.validate_coordinates(df)
    
    return df


if __name__ == '__main__':
    # Author: RSK World
    # Website: https://rskworld.in
    # Email: help@rskworld.in
    # Phone: +91 93305 39277
    
    # Generate and save sample data
    print("Generating sample geographic data...")
    df = generate_sample_data(n_points=1000)
    df.to_csv('sample_geographic_data.csv', index=False)
    print(f"Generated {len(df)} data points")
    print(f"Saved to 'sample_geographic_data.csv'")
    print(f"\nData Summary:")
    print(df.describe())
    print(f"\nRegion Distribution:")
    print(df['region'].value_counts())

