"""
Geographic Heatmap Visualizer
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This module provides functions for creating various types of geographic heatmaps using Plotly.
"""

# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from typing import Optional, List


def create_density_heatmap(df: pd.DataFrame,
                          lat_col: str = 'latitude',
                          lon_col: str = 'longitude',
                          intensity_col: str = 'intensity',
                          colorscale: str = 'Viridis',
                          radius: int = 20,
                          mapbox_style: str = 'open-street-map',
                          title: str = 'Geographic Heatmap - Data Density Visualization',
                          output_file: Optional[str] = 'geographic_heatmap_density.html') -> go.Figure:
    """
    Create a density heatmap visualization.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        colorscale: Color scale name
        radius: Radius for density calculation
        mapbox_style: Mapbox style
        title: Chart title
        output_file: Optional output HTML file path
        
    Returns:
        Plotly Figure object
    """
    fig = go.Figure()
    
    fig.add_trace(go.Densitymapbox(
        lat=df[lat_col],
        lon=df[lon_col],
        z=df[intensity_col],
        radius=radius,
        colorscale=colorscale,
        showscale=True,
        colorbar=dict(
            title="Intensity",
            titleside="right",
            titlefont=dict(size=14)
        ),
        hovertemplate='<b>Latitude:</b> %{lat}<br>' +
                      '<b>Longitude:</b> %{lon}<br>' +
                      '<b>Intensity:</b> %{z}<br>' +
                      '<extra></extra>'
    ))
    
    # Calculate center point
    center_lat = df[lat_col].mean()
    center_lon = df[lon_col].mean()
    
    fig.update_layout(
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        mapbox=dict(
            style=mapbox_style,
            center=dict(lat=center_lat, lon=center_lon),
            zoom=1.5
        ),
        height=700,
        margin=dict(l=0, r=0, t=50, b=0)
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"Density heatmap saved as '{output_file}'")
    
    return fig


def create_scatter_heatmap(df: pd.DataFrame,
                          lat_col: str = 'latitude',
                          lon_col: str = 'longitude',
                          color_col: str = 'intensity',
                          size_col: Optional[str] = 'intensity',
                          hover_cols: Optional[List[str]] = None,
                          colorscale: str = 'Plasma',
                          mapbox_style: str = 'open-street-map',
                          title: str = 'Geographic Heatmap - Scatter Plot with Intensity',
                          output_file: Optional[str] = 'geographic_heatmap_scatter.html') -> go.Figure:
    """
    Create a scatter plot heatmap with color-coded intensity.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        color_col: Column to use for coloring
        size_col: Column to use for sizing (optional)
        hover_cols: Additional columns to show in hover
        colorscale: Color scale name
        mapbox_style: Mapbox style
        title: Chart title
        output_file: Optional output HTML file path
        
    Returns:
        Plotly Figure object
    """
    hover_data = hover_cols if hover_cols else []
    
    fig = px.scatter_mapbox(
        df,
        lat=lat_col,
        lon=lon_col,
        color=color_col,
        size=size_col,
        hover_data=hover_data,
        color_continuous_scale=colorscale,
        size_max=15,
        zoom=1.5,
        height=700,
        title=title
    )
    
    # Calculate center point
    center_lat = df[lat_col].mean()
    center_lon = df[lon_col].mean()
    
    fig.update_layout(
        mapbox_style=mapbox_style,
        mapbox_center=dict(lat=center_lat, lon=center_lon),
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        margin=dict(l=0, r=0, t=50, b=0)
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"Scatter heatmap saved as '{output_file}'")
    
    return fig


def create_regional_heatmap(df: pd.DataFrame,
                           lat_col: str = 'latitude',
                           lon_col: str = 'longitude',
                           region_col: str = 'region',
                           intensity_col: str = 'intensity',
                           mapbox_style: str = 'open-street-map',
                           title: str = 'Geographic Heatmap - Regional Distribution',
                           output_file: Optional[str] = 'geographic_heatmap_regional.html') -> go.Figure:
    """
    Create a heatmap colored by region.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        region_col: Name of region column
        intensity_col: Name of intensity column
        mapbox_style: Mapbox style
        title: Chart title
        output_file: Optional output HTML file path
        
    Returns:
        Plotly Figure object
    """
    fig = px.scatter_mapbox(
        df,
        lat=lat_col,
        lon=lon_col,
        color=region_col,
        size=intensity_col,
        hover_data=[intensity_col],
        zoom=1.5,
        height=700,
        title=title
    )
    
    # Calculate center point
    center_lat = df[lat_col].mean()
    center_lon = df[lon_col].mean()
    
    fig.update_layout(
        mapbox_style=mapbox_style,
        mapbox_center=dict(lat=center_lat, lon=center_lon),
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        margin=dict(l=0, r=0, t=50, b=0)
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"Regional heatmap saved as '{output_file}'")
    
    return fig


def create_projection_comparison(df: pd.DataFrame,
                                lat_col: str = 'latitude',
                                lon_col: str = 'longitude',
                                intensity_col: str = 'intensity',
                                region_col: Optional[str] = None,
                                title: str = 'Geographic Heatmap - Multiple Projections Comparison',
                                output_file: Optional[str] = 'geographic_heatmap_projections.html') -> go.Figure:
    """
    Create a comparison of different map projections.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    
    Args:
        df: DataFrame with geographic data
        lat_col: Name of latitude column
        lon_col: Name of longitude column
        intensity_col: Name of intensity column
        region_col: Optional region column for hover text
        title: Chart title
        output_file: Optional output HTML file path
        
    Returns:
        Plotly Figure object
    """
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Mercator Projection', 'Natural Earth', 'Orthographic', 'Equirectangular'),
        specs=[[{"type": "scattergeo"}, {"type": "scattergeo"}],
               [{"type": "scattergeo"}, {"type": "scattergeo"}]]
    )
    
    hover_text = df[region_col].tolist() if region_col else None
    
    # Mercator Projection
    fig.add_trace(
        go.Scattergeo(
            lat=df[lat_col],
            lon=df[lon_col],
            mode='markers',
            marker=dict(
                size=df[intensity_col]/5,
                color=df[intensity_col],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(x=0.47, y=0.5, len=0.4)
            ),
            text=hover_text,
            hovertemplate='<b>Lat:</b> %{lat}<br>' +
                          '<b>Lon:</b> %{lon}<br>' +
                          '<extra></extra>'
        ),
        row=1, col=1
    )
    
    fig.update_geos(projection_type="mercator", row=1, col=1)
    
    # Natural Earth Projection
    fig.add_trace(
        go.Scattergeo(
            lat=df[lat_col],
            lon=df[lon_col],
            mode='markers',
            marker=dict(
                size=df[intensity_col]/5,
                color=df[intensity_col],
                colorscale='Plasma',
                showscale=False
            ),
            text=hover_text,
            hovertemplate='<b>Lat:</b> %{lat}<br>' +
                          '<b>Lon:</b> %{lon}<br>' +
                          '<extra></extra>'
        ),
        row=1, col=2
    )
    
    fig.update_geos(projection_type="natural earth", row=1, col=2)
    
    # Orthographic Projection
    fig.add_trace(
        go.Scattergeo(
            lat=df[lat_col],
            lon=df[lon_col],
            mode='markers',
            marker=dict(
                size=df[intensity_col]/5,
                color=df[intensity_col],
                colorscale='Inferno',
                showscale=False
            ),
            text=hover_text,
            hovertemplate='<b>Lat:</b> %{lat}<br>' +
                          '<b>Lon:</b> %{lon}<br>' +
                          '<extra></extra>'
        ),
        row=2, col=1
    )
    
    fig.update_geos(projection_type="orthographic", row=2, col=1)
    
    # Equirectangular Projection
    fig.add_trace(
        go.Scattergeo(
            lat=df[lat_col],
            lon=df[lon_col],
            mode='markers',
            marker=dict(
                size=df[intensity_col]/5,
                color=df[intensity_col],
                colorscale='Cividis',
                showscale=False
            ),
            text=hover_text,
            hovertemplate='<b>Lat:</b> %{lat}<br>' +
                          '<b>Lon:</b> %{lon}<br>' +
                          '<extra></extra>'
        ),
        row=2, col=2
    )
    
    fig.update_geos(projection_type="equirectangular", row=2, col=2)
    
    fig.update_layout(
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        height=900,
        showlegend=False
    )
    
    if output_file:
        fig.write_html(output_file)
        print(f"Projections comparison saved as '{output_file}'")
    
    return fig


if __name__ == '__main__':
    # Author: RSK World
    # Website: https://rskworld.in
    # Email: help@rskworld.in
    # Phone: +91 93305 39277
    
    from data_processor import generate_sample_data
    
    # Generate sample data
    print("Generating sample data...")
    df = generate_sample_data(n_points=1000)
    
    # Create all visualizations
    print("\nCreating density heatmap...")
    create_density_heatmap(df)
    
    print("\nCreating scatter heatmap...")
    create_scatter_heatmap(df, hover_cols=['region'])
    
    print("\nCreating regional heatmap...")
    create_regional_heatmap(df)
    
    print("\nCreating projections comparison...")
    create_projection_comparison(df, region_col='region')
    
    print("\nAll visualizations created successfully!")

