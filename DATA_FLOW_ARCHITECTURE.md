# 📊 Data Flow Architecture

## End-to-End Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           DATA FLOW DIAGRAM                                  │
└─────────────────────────────────────────────────────────────────────────────┘

PHASE 1: DATA COLLECTION
════════════════════════════════════════════════════════════════════════════════
  
  ┌──────────────────────┐
  │  Hugging Face API    │
  │  (list_models)       │
  └──────────────┬───────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ collect_model_emissions(limit=10000)                         │
  │  • Fetch models with metadata & card data                   │
  │  • Extract CO2 emissions field                              │
  │  • Filter: Only models with reported CO2                    │
  │  • Extract: model_id, downloads, author, tags, etc         │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ Output: DataFrame with model metadata + CO2 values           │
  │  Columns: model_id, co2_emissions, downloads, author, ...   │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ save_results(df)                                             │
  │  • Sort by downloads (descending)                           │
  │  • Save timestamped CSV: co2_emissions_YYYYMMDD_HHMMSS.csv │
  │  • Save latest CSV: co2_emissions_latest.csv                │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ FILES: /Users/ganaibm/Documents/AI/                         │
  │  ├── co2_emissions_latest.csv     [Latest snapshot]         │
  │  └── co2_emissions_YYYYMMDD_*.csv [Historical records]      │
  └──────────────┬───────────────────────────────────────────────┘


PHASE 2: DATA CLEANING & PREPROCESSING
════════════════════════════════════════════════════════════════════════════════

  ┌──────────────────────────────────────────────────────────────┐
  │ Load: pd.read_csv('co2_emissions_latest.csv')                │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ extract_co2_value(co2_str)                                   │
  │  • Handle multiple formats:                                 │
  │    - Direct float values                                    │
  │    - Dict string representations                           │
  │    - Strings with units                                    │
  │  • Convert to numeric CO2 values (kg)                       │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ df['co2_numeric'] = df['co2_emissions'].apply(extract...)    │
  │ df_clean = df[df['co2_numeric'].notna()]                     │
  │                                                              │
  │ Remove rows with missing/invalid CO2 values                 │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ CLEANED DATASET: df_clean                                    │
  │  • Only valid numeric CO2 values                            │
  │  • Ready for analysis & visualization                       │
  └──────────────┬───────────────────────────────────────────────┘


PHASE 3: EXPLORATORY DATA ANALYSIS & ENRICHMENT
════════════════════════════════════════════════════════════════════════════════

  ┌──────────────────────────────────────────────────────────────┐
  │ collect_model_emissions_enriched()  [OPTIONAL]               │
  │  For models without reported CO2:                           │
  │  ├─ get_model_parameters(model_info)                        │
  │  ├─ estimate_co2_from_parameters(num_params, hours, hw)    │
  │  └─ parse_parameter_string() - normalize 110M, 7B, etc     │
  │                                                              │
  │ Result: Add estimated CO2 for unreported models             │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ CATEGORIZATION & STATISTICS                                  │
  │  ├─ categorize_emission() - Low/Medium/High/VeryHigh/Extreme│
  │  ├─ Basic stats (mean, median, count)                       │
  │  ├─ Grouping by: author, task (pipeline_tag), library       │
  │  └─ Comparison: compare_models(model_ids_list)             │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ ENRICHED ANALYSIS DATA                                       │
  │  • Co-emission estimates                                    │
  │  • Category assignments                                      │
  │  • Statistical summaries                                    │
  └──────────────┬───────────────────────────────────────────────┘


PHASE 4: VISUALIZATION & EXPLORATION
════════════════════════════════════════════════════════════════════════════════

  ┌──────────────────────────────────────────────────────────────┐
  │ VISUALIZATION 1: Horizontal Bar Chart                        │
  │  • Top N models by CO2 emissions                            │
  │  • Best for readable model names                            │
  │  OUTPUT: co2_emissions_bar_chart.png                        │
  └──────────────┬───────────────────────────────────────────────┘
                 │
  ┌──────────────┴───────────────────────────────────────────────┐
  │ VISUALIZATION 2: Histogram (Distribution)                    │
  │  • Linear scale: Simple distribution view                   │
  │  • Log scale: Better for wide value ranges                  │
  │  OUTPUT: co2_emissions_histogram.png                        │
  │           co2_emissions_histogram_linear.png                │
  │           co2_emissions_histogram_log.png                   │
  └──────────────┬───────────────────────────────────────────────┘
                 │
  ┌──────────────┴───────────────────────────────────────────────┐
  │ VISUALIZATION 3: Combined View                               │
  │  • Bar chart (top 10) + Distribution (histogram)            │
  │  • Side-by-side comparison                                  │
  │  OUTPUT: co2_emissions_combined.png                         │
  └──────────────┬───────────────────────────────────────────────┘
                 │
  ┌──────────────┴───────────────────────────────────────────────┐
  │ VISUALIZATION 4: Category Distribution                       │
  │  • Count by emission category                               │
  │  • Color-coded severity levels                              │
  │  OUTPUT: co2_emissions_categories.png                       │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ PNG FILES: /Users/ganaibm/Documents/AI/                     │
  │  ├── co2_emissions_bar_chart.png                            │
  │  ├── co2_emissions_histogram.png                            │
  │  ├── co2_emissions_histogram_linear.png                     │
  │  ├── co2_emissions_histogram_log.png                        │
  │  ├── co2_emissions_histogram_comparison.png                 │
  │  ├── co2_emissions_combined.png                             │
  │  └── co2_emissions_categories.png                           │
  └──────────────────────────────────────────────────────────────┘


PHASE 5: INTERACTIVE EXPLORATION (OPTIONAL)
════════════════════════════════════════════════════════════════════════════════

  ┌──────────────────────────────────────────────────────────────┐
  │ search_green_models(task, max_emissions)                     │
  │  • Gradio web interface                                     │
  │  • Filter by: task type, max CO2 threshold                  │
  │  • Return ranked models with emissions data                 │
  └──────────────┬───────────────────────────────────────────────┘
                 │
                 ▼
  ┌──────────────────────────────────────────────────────────────┐
  │ Web UI: http://localhost:7860                                │
  │  • Interactive model selection                              │
  │  • Real-time filtering & display                            │
  └──────────────────────────────────────────────────────────────┘


════════════════════════════════════════════════════════════════════════════════
                            DATA FLOW SUMMARY
════════════════════════════════════════════════════════════════════════════════

INPUT:  Hugging Face API (10K+ models with metadata)
        │
        ├─► COLLECT: Query models with CO2 data
        ├─► CLEAN: Handle multiple data formats, remove nulls
        ├─► ENRICH: Estimate CO2 for unreported models (optional)
        ├─► ANALYZE: Calculate stats, categorize, compare
        ├─► VISUALIZE: Generate 4+ chart types
        │
OUTPUT: 
  • CSVs: co2_emissions_latest.csv, timestamped backups
  • PNGs: 7+ visualization files
  • Web UI: Interactive Gradio interface (optional)
```

## Key Functions & Their Roles

| Function | Purpose | Input | Output |
|----------|---------|-------|--------|
| `collect_model_emissions()` | Fetch models from HF API | limit | DataFrame |
| `save_results()` | Persist data to CSV | DataFrame | File paths |
| `extract_co2_value()` | Parse CO2 strings | co2_str | float |
| `estimate_co2_from_parameters()` | Calculate CO2 from model size | parameters | CO2 kg |
| `get_model_parameters()` | Extract/estimate model params | model_info | millions |
| `categorize_emission()` | Assign emission severity | co2_value | category |
| `compare_models()` | Side-by-side model comparison | model_ids | DataFrame |
| Visualizations | Create charts (4 types) | df_clean | PNG files |
| `search_green_models()` | Interactive web search | task, limit | DataFrame |
