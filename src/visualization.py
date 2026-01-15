"""
Data Visualization Module for CO2 Emissions Analysis

Creates charts and visualizations for CO2 emissions data.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from typing import Optional


class CO2Visualizer:
    """Create visualizations for CO2 emissions data"""
    
    def __init__(self, output_dir: str = "./outputs"):
        """
        Initialize visualizer.
        
        Args:
            output_dir: Directory to save visualization files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    @staticmethod
    def extract_co2_value(co2_str) -> Optional[float]:
        """
        Extract numeric CO2 value from various formats.
        
        Handles: numbers, dicts, strings with units
        
        Args:
            co2_str: Raw CO2 value from model card
            
        Returns:
            Float value or None if invalid
        """
        if pd.isna(co2_str):
            return None
        
        # If it's already a number
        try:
            return float(co2_str)
        except (ValueError, TypeError):
            pass
        
        # If it's a string representation of dict
        if isinstance(co2_str, str) and 'emissions' in co2_str:
            try:
                import ast
                data = ast.literal_eval(co2_str)
                if isinstance(data, dict):
                    return float(data.get('emissions', 0))
            except:
                pass
        
        return None
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean CO2 emissions data.
        
        Args:
            df: Raw DataFrame from data collection
            
        Returns:
            Cleaned DataFrame with numeric CO2 values
        """
        df['co2_numeric'] = df['co2_emissions'].apply(self.extract_co2_value)
        df_clean = df[df['co2_numeric'].notna()].copy()
        df_clean = df_clean.sort_values('co2_numeric', ascending=False)
        
        print(f"📊 Cleaned data: {len(df_clean)} models with valid CO2 values\n")
        return df_clean
    
    def plot_top_emitters(self, df_clean: pd.DataFrame, top_n: int = 15) -> Path:
        """
        Create horizontal bar chart of top CO2 emitters.
        
        Args:
            df_clean: Cleaned DataFrame
            top_n: Number of top models to show
            
        Returns:
            Path to saved figure
        """
        df_top = df_clean.head(top_n)
        
        fig, ax = plt.subplots(figsize=(12, 8))
        bars = ax.barh(df_top['model_id'], df_top['co2_numeric'], color='#2E7D32')
        
        ax.set_xlabel('CO2 Emissions (kg)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Model ID', fontsize=12, fontweight='bold')
        ax.set_title(f'Top {top_n} AI Models by CO2 Emissions', 
                     fontsize=14, fontweight='bold', pad=20)
        
        # Add value labels
        for bar, value in zip(bars, df_top['co2_numeric']):
            if value >= 1000000:
                label = f'{value/1000000:.1f}M kg'
            elif value >= 1000:
                label = f'{value/1000:.1f}K kg'
            else:
                label = f'{value:.1f} kg'
            
            ax.text(value, bar.get_y() + bar.get_height()/2, 
                   f'  {label}', va='center', fontsize=9, fontweight='bold')
        
        ax.grid(axis='x', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        plt.tight_layout()
        
        output_path = self.output_dir / "co2_emissions_bar_chart.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✅ Saved bar chart to: {output_path}")
        plt.close()
        
        return output_path
    
    def plot_distribution_histogram(self, df_clean: pd.DataFrame, 
                                   use_log_scale: bool = True) -> Path:
        """
        Create histogram of CO2 distribution.
        
        Args:
            df_clean: Cleaned DataFrame
            use_log_scale: Whether to use log scale for x-axis
            
        Returns:
            Path to saved figure
        """
        fig, ax = plt.subplots(figsize=(12, 6))
        co2_values = df_clean['co2_numeric']
        
        if use_log_scale:
            bins = np.logspace(np.log10(co2_values.min()), 
                              np.log10(co2_values.max()), 15)
            ax.set_xscale('log')
            color = '#FF6B6B'
            scale_label = ' - Log Scale'
        else:
            bins = 20
            color = '#1976D2'
            scale_label = ''
        
        ax.hist(co2_values, bins=bins, color=color, 
                edgecolor='black', alpha=0.7, linewidth=1.2)
        
        ax.set_xlabel(f'CO2 Emissions (kg){scale_label}', fontsize=12, fontweight='bold')
        ax.set_ylabel('Number of Models', fontsize=12, fontweight='bold')
        ax.set_title('Distribution of CO2 Emissions Across AI Models', 
                     fontsize=14, fontweight='bold', pad=20)
        
        # Add statistics
        mean_co2 = co2_values.mean()
        median_co2 = co2_values.median()
        stats_text = f'Mean: {mean_co2:,.0f} kg\nMedian: {median_co2:,.0f} kg\nTotal Models: {len(co2_values)}'
        
        ax.text(0.98, 0.97, stats_text,
                transform=ax.transAxes,
                fontsize=10,
                verticalalignment='top',
                horizontalalignment='right',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.7))
        
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        plt.tight_layout()
        
        scale_str = "_log" if use_log_scale else "_linear"
        output_path = self.output_dir / f"co2_emissions_histogram{scale_str}.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✅ Saved histogram to: {output_path}")
        plt.close()
        
        return output_path
    
    def plot_categories(self, df_clean: pd.DataFrame) -> Path:
        """
        Create bar chart of models by emission category.
        
        Args:
            df_clean: Cleaned DataFrame
            
        Returns:
            Path to saved figure
        """
        # Categorize emissions
        def categorize_emission(value):
            if value < 10:
                return 'Low (<10 kg)'
            elif value < 100:
                return 'Medium (10-100 kg)'
            elif value < 1000:
                return 'High (100-1K kg)'
            elif value < 10000:
                return 'Very High (1K-10K kg)'
            else:
                return 'Extreme (>10K kg)'
        
        df_clean['category'] = df_clean['co2_numeric'].apply(categorize_emission)
        
        # Count by category
        category_counts = df_clean['category'].value_counts().reindex([
            'Low (<10 kg)',
            'Medium (10-100 kg)',
            'High (100-1K kg)',
            'Very High (1K-10K kg)',
            'Extreme (>10K kg)'
        ], fill_value=0)
        
        # Create bar chart
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = ['#4CAF50', '#FFC107', '#FF9800', '#F44336', '#9C27B0']
        bars = ax.bar(range(len(category_counts)), category_counts.values, color=colors)
        
        ax.set_xticks(range(len(category_counts)))
        ax.set_xticklabels(category_counts.index, rotation=15, ha='right')
        ax.set_ylabel('Number of Models', fontsize=12, fontweight='bold')
        ax.set_title('AI Models by CO2 Emission Category', 
                     fontsize=14, fontweight='bold', pad=20)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}',
                   ha='center', va='bottom', fontweight='bold')
        
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_axisbelow(True)
        plt.tight_layout()
        
        output_path = self.output_dir / "co2_emissions_categories.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✅ Saved category chart to: {output_path}")
        plt.close()
        
        return output_path


if __name__ == "__main__":
    # Example usage
    # Load data
    df = pd.read_csv("./outputs/co2_emissions_latest.csv")
    
    # Initialize visualizer
    viz = CO2Visualizer(output_dir="./outputs")
    
    # Clean data
    df_clean = viz.clean_data(df)
    
    # Create visualizations
    viz.plot_top_emitters(df_clean)
    viz.plot_distribution_histogram(df_clean, use_log_scale=True)
    viz.plot_categories(df_clean)
    
    print("\n✅ All visualizations created!")
