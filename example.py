"""
Example script to generate geographic heatmaps
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This script demonstrates how to use the geographic heatmap visualizer.
"""

# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

from data_processor import generate_sample_data
from visualizer import (
    create_density_heatmap,
    create_scatter_heatmap,
    create_regional_heatmap,
    create_projection_comparison
)

def main():
    """
    Main function to generate all heatmap visualizations.
    
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    """
    print("=" * 60)
    print("Geographic Heatmap with Plotly - Example Script")
    print("Author: RSK World")
    print("Website: https://rskworld.in")
    print("=" * 60)
    print()
    
    # Generate sample data
    print("Step 1: Generating sample geographic data...")
    df = generate_sample_data(n_points=1000, seed=42)
    print(f"✓ Generated {len(df)} data points")
    print(f"✓ Saved to 'sample_geographic_data.csv'")
    print()
    
    # Create density heatmap
    print("Step 2: Creating density heatmap...")
    create_density_heatmap(
        df,
        output_file='geographic_heatmap_density.html'
    )
    print()
    
    # Create scatter heatmap
    print("Step 3: Creating scatter heatmap...")
    create_scatter_heatmap(
        df,
        hover_cols=['region'],
        output_file='geographic_heatmap_scatter.html'
    )
    print()
    
    # Create regional heatmap
    print("Step 4: Creating regional heatmap...")
    create_regional_heatmap(
        df,
        output_file='geographic_heatmap_regional.html'
    )
    print()
    
    # Create projections comparison
    print("Step 5: Creating projections comparison...")
    create_projection_comparison(
        df,
        region_col='region',
        output_file='geographic_heatmap_projections.html'
    )
    print()
    
    print("=" * 60)
    print("All visualizations created successfully!")
    print("Open the HTML files in your browser to view the heatmaps.")
    print("=" * 60)

if __name__ == '__main__':
    main()

