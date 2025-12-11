"""
Advanced Features for Geographic Heatmap Visualization
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module provides advanced features including animations, clustering, statistical analysis, and more.
"""

# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from typing import Optional, List, Dict, Tuple
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

try:
    from sklearn.cluster import KMeans, DBSCAN
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    print("Warning: scikit-learn not available. Clustering features will be limited.")


def create_animated_heatmap(df: pd.DataFrame,
                           lat_col: str = 'latitude',
                           lon_col: str = 'longitude',
                           intensity_col: str = 'intensity',
                           time_col: str = 'date',
                           colorscale: str = 'Viridis',
                           title: str = 'Animated Geographic Heatmap',
                           output_file: Optional[str] = 'geographic_heatmap_animated.html') -> go.Figure:
    """
    Create an animated heatmap that shows changes over time.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic and time data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        time_col: Name of time/date column
        colorscale: Color scale name
        title: Chart title
        output_file: Optional output HTML file path
        
    Returns:
        Plotly Figure object with animation
    """
    # Ensure time column is datetime
    if not pd.api.types.is_datetime64_any_dtype(df[time_col]):
        df[time_col] = pd.to_datetime(df[time_col])
    
    # Sort by time
    df = df.sort_values(time_col)
    
    # Create animation frame column
    if pd.api.types.is_datetime64_any_dtype(df[time_col]):
        df['animation_frame'] = df[time_col].dt.strftime('%Y-%m-%d')
    else:
        df['animation_frame'] = df[time_col].astype(str)
    
    # Create animated scatter plot
    fig = px.scatter_geo(
        df,
        lat=lat_col,
        lon=lon_col,
        color=intensity_col,
        size=intensity_col,
        animation_frame='animation_frame',
        color_continuous_scale=colorscale,
        size_max=20,
        title=title,
        projection='natural earth'
    )
    
    fig.update_layout(
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        height=700,
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='natural earth'
        )
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"Animated heatmap saved as '{output_file}'")
    
    return fig


def create_clustered_heatmap(df: pd.DataFrame,
                            lat_col: str = 'latitude',
                            lon_col: str = 'longitude',
                            intensity_col: str = 'intensity',
                            n_clusters: int = 5,
                            method: str = 'kmeans',
                            output_file: Optional[str] = 'geographic_heatmap_clustered.html') -> Tuple[go.Figure, pd.DataFrame]:
    """
    Create a heatmap with data points clustered using machine learning algorithms.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        n_clusters: Number of clusters for KMeans
        method: Clustering method ('kmeans' or 'dbscan')
        output_file: Optional output HTML file path
        
    Returns:
        Tuple of (Plotly Figure, DataFrame with cluster labels)
    """
    if not SKLEARN_AVAILABLE:
        raise ImportError("scikit-learn is required for clustering. Install it with: pip install scikit-learn")
    
    df_clustered = df.copy()
    
    # Prepare data for clustering
    coords = df_clustered[[lat_col, lon_col]].values
    
    if method.lower() == 'kmeans':
        clusterer = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        df_clustered['cluster'] = clusterer.fit_predict(coords)
    elif method.lower() == 'dbscan':
        clusterer = DBSCAN(eps=5.0, min_samples=5)
        df_clustered['cluster'] = clusterer.fit_predict(coords)
    else:
        raise ValueError("Method must be 'kmeans' or 'dbscan'")
    
    # Create visualization
    fig = px.scatter_mapbox(
        df_clustered,
        lat=lat_col,
        lon=lon_col,
        color='cluster',
        size=intensity_col,
        hover_data=[intensity_col],
        color_discrete_sequence=px.colors.qualitative.Set3,
        zoom=1.5,
        height=700,
        title='Geographic Heatmap - Clustered Data'
    )
    
    center_lat = df_clustered[lat_col].mean()
    center_lon = df_clustered[lon_col].mean()
    
    fig.update_layout(
        mapbox_style='open-street-map',
        mapbox_center=dict(lat=center_lat, lon=center_lon),
        title={
            'text': 'Geographic Heatmap - Clustered Data',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        margin=dict(l=0, r=0, t=50, b=0)
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"Clustered heatmap saved as '{output_file}'")
    
    return fig, df_clustered


def create_3d_heatmap(df: pd.DataFrame,
                      lat_col: str = 'latitude',
                      lon_col: str = 'longitude',
                      intensity_col: str = 'intensity',
                      title: str = '3D Geographic Heatmap',
                      output_file: Optional[str] = 'geographic_heatmap_3d.html') -> go.Figure:
    """
    Create a 3D visualization of geographic data with intensity as height.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        title: Chart title
        output_file: Optional output HTML file path
        
    Returns:
        Plotly Figure object
    """
    fig = go.Figure(data=go.Scatter3d(
        x=df[lon_col],
        y=df[lat_col],
        z=df[intensity_col],
        mode='markers',
        marker=dict(
            size=5,
            color=df[intensity_col],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Intensity")
        ),
        text=df.get('region', ''),
        hovertemplate='<b>Lat:</b> %{y}<br>' +
                      '<b>Lon:</b> %{x}<br>' +
                      '<b>Intensity:</b> %{z}<br>' +
                      '<extra></extra>'
    ))
    
    fig.update_layout(
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        scene=dict(
            xaxis_title='Longitude',
            yaxis_title='Latitude',
            zaxis_title='Intensity',
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        ),
        height=700
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"3D heatmap saved as '{output_file}'")
    
    return fig


def create_contour_heatmap(df: pd.DataFrame,
                          lat_col: str = 'latitude',
                          lon_col: str = 'longitude',
                          intensity_col: str = 'intensity',
                          title: str = 'Geographic Heatmap with Contour Lines',
                          output_file: Optional[str] = 'geographic_heatmap_contour.html') -> go.Figure:
    """
    Create a heatmap with contour lines showing intensity levels.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        title: Chart title
        output_file: Optional output HTML file path
        
    Returns:
        Plotly Figure object
    """
    # Create grid for contour
    lat_min, lat_max = df[lat_col].min(), df[lat_col].max()
    lon_min, lon_max = df[lon_col].min(), df[lon_col].max()
    
    lat_range = np.linspace(lat_min, lat_max, 50)
    lon_range = np.linspace(lon_min, lon_max, 50)
    lat_grid, lon_grid = np.meshgrid(lat_range, lon_range)
    
    # Interpolate intensity values
    from scipy.interpolate import griddata
    try:
        intensity_grid = griddata(
            (df[lat_col].values, df[lon_col].values),
            df[intensity_col].values,
            (lat_grid, lon_grid),
            method='cubic'
        )
    except ImportError:
        # Fallback to simple method
        intensity_grid = np.zeros_like(lat_grid)
        for i in range(len(lat_range)):
            for j in range(len(lon_range)):
                dist = np.sqrt((df[lat_col] - lat_range[i])**2 + (df[lon_col] - lon_range[j])**2)
                intensity_grid[j, i] = df[intensity_col].iloc[dist.idxmin()]
    
    fig = go.Figure()
    
    # Add contour
    fig.add_trace(go.Contour(
        x=lon_range,
        y=lat_range,
        z=intensity_grid,
        colorscale='Viridis',
        showscale=True,
        contours=dict(
            showlines=True,
            start=intensity_grid.min(),
            end=intensity_grid.max(),
            size=(intensity_grid.max() - intensity_grid.min()) / 10
        )
    ))
    
    # Add scatter points
    fig.add_trace(go.Scatter(
        x=df[lon_col],
        y=df[lat_col],
        mode='markers',
        marker=dict(
            size=5,
            color=df[intensity_col],
            colorscale='Plasma',
            showscale=False
        ),
        text=df.get('region', ''),
        hovertemplate='<b>Lat:</b> %{y}<br>' +
                      '<b>Lon:</b> %{x}<br>' +
                      '<b>Intensity:</b> %{customdata}<br>' +
                      '<extra></extra>',
        customdata=df[intensity_col]
    ))
    
    fig.update_layout(
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        xaxis_title='Longitude',
        yaxis_title='Latitude',
        height=700
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"Contour heatmap saved as '{output_file}'")
    
    return fig


def detect_hotspots(df: pd.DataFrame,
                   lat_col: str = 'latitude',
                   lon_col: str = 'longitude',
                   intensity_col: str = 'intensity',
                   threshold_percentile: float = 90) -> pd.DataFrame:
    """
    Detect hotspots (areas with unusually high intensity) in geographic data.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        threshold_percentile: Percentile threshold for hotspot detection (default 90)
        
    Returns:
        DataFrame with hotspot labels
    """
    df_hotspots = df.copy()
    
    # Calculate threshold
    threshold = np.percentile(df[intensity_col], threshold_percentile)
    
    # Label hotspots
    df_hotspots['is_hotspot'] = df_hotspots[intensity_col] >= threshold
    df_hotspots['hotspot_category'] = pd.cut(
        df_hotspots[intensity_col],
        bins=[0, threshold, df_hotspots[intensity_col].max()],
        labels=['Normal', 'Hotspot']
    )
    
    return df_hotspots


def create_hotspot_heatmap(df: pd.DataFrame,
                          lat_col: str = 'latitude',
                          lon_col: str = 'longitude',
                          intensity_col: str = 'intensity',
                          threshold_percentile: float = 90,
                          output_file: Optional[str] = 'geographic_heatmap_hotspots.html') -> go.Figure:
    """
    Create a heatmap highlighting detected hotspots.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        threshold_percentile: Percentile threshold for hotspot detection
        output_file: Optional output HTML file path
        
    Returns:
        Plotly Figure object
    """
    df_hotspots = detect_hotspots(df, lat_col, lon_col, intensity_col, threshold_percentile)
    
    fig = px.scatter_mapbox(
        df_hotspots,
        lat=lat_col,
        lon=lon_col,
        color='hotspot_category',
        size=intensity_col,
        hover_data=[intensity_col],
        color_discrete_map={'Normal': 'blue', 'Hotspot': 'red'},
        zoom=1.5,
        height=700,
        title='Geographic Heatmap - Hotspot Detection'
    )
    
    center_lat = df_hotspots[lat_col].mean()
    center_lon = df_hotspots[lon_col].mean()
    
    fig.update_layout(
        mapbox_style='open-street-map',
        mapbox_center=dict(lat=center_lat, lon=center_lon),
        title={
            'text': f'Geographic Heatmap - Hotspot Detection (Top {100-threshold_percentile}%)',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        margin=dict(l=0, r=0, t=50, b=0)
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"Hotspot heatmap saved as '{output_file}'")
    
    return fig


def aggregate_by_time_period(df: pd.DataFrame,
                           time_col: str,
                           lat_col: str = 'latitude',
                           lon_col: str = 'longitude',
                           intensity_col: str = 'intensity',
                           period: str = 'D') -> pd.DataFrame:
    """
    Aggregate geographic data by time periods (daily, weekly, monthly, etc.).
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic and time data
        time_col: Name of time column
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        period: Time period ('D' for daily, 'W' for weekly, 'M' for monthly)
        
    Returns:
        Aggregated DataFrame
    """
    df_agg = df.copy()
    
    if not pd.api.types.is_datetime64_any_dtype(df_agg[time_col]):
        df_agg[time_col] = pd.to_datetime(df_agg[time_col])
    
    df_agg['period'] = df_agg[time_col].dt.to_period(period)
    
    aggregated = df_agg.groupby(['period', lat_col, lon_col]).agg({
        intensity_col: ['mean', 'sum', 'count']
    }).reset_index()
    
    aggregated.columns = ['period', lat_col, lon_col, 'avg_intensity', 'total_intensity', 'count']
    
    return aggregated


def export_to_image(fig: go.Figure,
                   filename: str,
                   format: str = 'png',
                   width: int = 1920,
                   height: int = 1080) -> None:
    """
    Export Plotly figure to image file.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        fig: Plotly Figure object
        filename: Output filename
        format: Image format ('png', 'jpg', 'svg', 'pdf')
        width: Image width in pixels
        height: Image height in pixels
    """
    try:
        fig.write_image(filename, width=width, height=height)
        print(f"Image exported to '{filename}'")
    except Exception as e:
        print(f"Error exporting image: {e}")
        print("Note: Image export requires kaleido. Install with: pip install kaleido")


if __name__ == '__main__':
    # Author: RSK World
    # Website: https://rskworld.in
    # Email: help@rskworld.in
    # Phone: +91 93305 39277
    
    from data_processor import generate_sample_data
    
    print("Testing advanced features...")
    
    # Generate sample data
    df = generate_sample_data(n_points=1000)
    
    # Test 3D heatmap
    print("\nCreating 3D heatmap...")
    create_3d_heatmap(df)
    
    # Test hotspot detection
    print("\nCreating hotspot heatmap...")
    create_hotspot_heatmap(df)
    
    # Test clustering (if sklearn available)
    if SKLEARN_AVAILABLE:
        print("\nCreating clustered heatmap...")
        create_clustered_heatmap(df, n_clusters=5)
    
    print("\nAdvanced features test completed!")

