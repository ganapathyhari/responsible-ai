"""
Data Collection Module for Hugging Face Models

Fetches model metadata and CO2 emissions from Hugging Face Hub API.
"""

import pandas as pd
from huggingface_hub import HfApi
from tqdm import tqdm
from pathlib import Path
from datetime import datetime
import os


class CO2DataCollector:
    """Collect models with CO2 emission data from Hugging Face Hub"""
    
    def __init__(self, output_dir: str = None):
        """
        Initialize the data collector.
        
        Args:
            output_dir: Directory to save output files. Defaults to current directory.
        """
        self.api = HfApi()
        self.output_dir = Path(output_dir) if output_dir else Path.cwd()
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def collect_model_emissions(self, limit: int = 10000) -> pd.DataFrame:
        """
        Collect models with CO2 emission data from Hugging Face Hub.
        
        Args:
            limit: Maximum number of models to scan
            
        Returns:
            DataFrame with model metadata and CO2 emissions
        """
        all_models_data = []
        models_checked = 0
        models_with_co2 = 0
        
        print(f"🔍 Scanning up to {limit} models for CO2 emission data...\n")
        
        try:
            models = self.api.list_models(limit=limit, cardData=True, full=True)
            models_list = list(tqdm(models, desc="Fetching models"))
            
            print(f"\n📦 Processing {len(models_list)} models...\n")
            
            for model in tqdm(models_list, desc="Checking for CO2 data"):
                models_checked += 1
                
                if not model.cardData:
                    continue
                
                co2_emissions = model.cardData.get("co2_eq_emissions")
                
                if co2_emissions and co2_emissions != "N/A":
                    models_with_co2 += 1
                    
                    model_data = {
                        'model_id': model.modelId,
                        'co2_emissions': co2_emissions,
                        'author': getattr(model, 'author', 'Unknown'),
                        'downloads': getattr(model, 'downloads', 0),
                        'likes': getattr(model, 'likes', 0),
                        'tags': ','.join(model.tags) if model.tags else '',
                        'library_name': getattr(model, 'library_name', 'Unknown'),
                        'pipeline_tag': getattr(model, 'pipeline_tag', 'Unknown'),
                    }
                    
                    all_models_data.append(model_data)
            
        except Exception as e:
            print(f"❌ Error: {str(e)}")
        
        print(f"\n✅ Scan complete!")
        print(f"📊 Models checked: {models_checked}")
        print(f"🌱 Models with CO2: {models_with_co2}")
        if models_checked > 0:
            print(f"📈 Percentage: {models_with_co2/models_checked*100:.2f}%")
        
        return pd.DataFrame(all_models_data)
    
    def save_results(self, df: pd.DataFrame) -> tuple:
        """
        Save results to CSV files.
        
        Args:
            df: DataFrame with model data
            
        Returns:
            Tuple of (timestamped_file, latest_file) paths
        """
        if df.empty:
            print("❌ No data to save")
            return None
        
        # Sort by downloads
        df_sorted = df.sort_values('downloads', ascending=False)
        
        # Generate timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Save timestamped version
        timestamped_file = self.output_dir / f"co2_emissions_{timestamp}.csv"
        df_sorted.to_csv(timestamped_file, index=False)
        
        # Save latest version (overwrite each time)
        latest_file = self.output_dir / "co2_emissions_latest.csv"
        df_sorted.to_csv(latest_file, index=False)
        
        print(f"\n✅ Files saved successfully:")
        print(f"  📄 Timestamped: {timestamped_file}")
        print(f"  📄 Latest: {latest_file}")
        print(f"  📊 Records: {len(df_sorted)}")
        print(f"  💾 Size: {timestamped_file.stat().st_size / 1024:.2f} KB")
        
        return timestamped_file, latest_file


def main():
    """Main execution function"""
    print("="*80)
    print("🌱 HUGGING FACE CO2 EMISSIONS TRACKER")
    print("="*80 + "\n")
    
    # Initialize collector
    collector = CO2DataCollector(output_dir="./outputs")
    
    # Collect data
    df = collector.collect_model_emissions(limit=10000)
    
    # Process and save
    if not df.empty:
        print("\n" + "="*80)
        print("📋 TOP 20 MODELS WITH CO2 DATA")
        print("="*80 + "\n")
        
        df_sorted = df.sort_values('downloads', ascending=False)
        print(df_sorted[['model_id', 'co2_emissions', 'downloads', 'pipeline_tag']].head(20).to_string(index=False))
        
        # Save
        collector.save_results(df)
        
        # Statistics
        print("\n" + "="*80)
        print("📈 STATISTICS")
        print("="*80)
        print(f"Total models with CO2: {len(df)}")
        print(f"Unique authors: {df['author'].nunique()}")
        
        if not df['pipeline_tag'].mode().empty:
            print(f"Most common task: {df['pipeline_tag'].mode().values[0]}")
        
        if len(df_sorted) > 0:
            print(f"\nMost popular model:")
            print(f"  Model: {df_sorted.iloc[0]['model_id']}")
            print(f"  Downloads: {df_sorted.iloc[0]['downloads']:,}")
            print(f"  CO2: {df_sorted.iloc[0]['co2_emissions']}")
        
        print(f"\nTop 5 tasks by model count:")
        for task, count in df['pipeline_tag'].value_counts().head(5).items():
            print(f"  {task}: {count} models")
    
    else:
        print("\n❌ No models with CO2 emission data found.")


if __name__ == "__main__":
    main()
