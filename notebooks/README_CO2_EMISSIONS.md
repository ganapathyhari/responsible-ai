# CO2 Emissions Tracker Notebook Guide

## 📖 Overview

This notebook analyzes CO2 emissions from AI models hosted on Hugging Face Hub, providing insights into the environmental cost of training and deploying large language models.

**Notebook**: `co2_emissions_tracker.ipynb`

---

## 🎯 Learning Objectives

After running this notebook, you will:
1. Understand how to collect model metadata from Hugging Face Hub
2. Extract and clean CO2 emissions data (reported + estimated)
3. Visualize distributions and comparisons of model emissions
4. Identify low-emission alternatives to popular models
5. Learn CO2 estimation methodology for models without reported data

---

## 📋 Prerequisites

```bash
pip install -r requirements.txt
```

**Required Libraries:**
- `huggingface_hub` — Data collection from Hub
- `pandas` — Data manipulation
- `numpy` — Numerical computing
- `matplotlib`, `seaborn` — Visualization
- `tqdm` — Progress tracking

---

## 🔄 Workflow

### **Section 1: Data Collection**
Fetches model metadata from Hugging Face Hub API.

```python
collect_model_emissions(limit=10000)
```

**Output:**
- Model ID, CO2 emissions, author, downloads, likes, task type
- CSV files: `co2_emissions_latest.csv` (timestamped + latest version)

**Time**: ~5-10 minutes for 10K models

---

### **Section 2: Data Cleaning**

Extracts numeric CO2 values from various formats:
- Direct numbers: `5000`
- Dict strings: `{'emissions': 5000, 'location': 'US'}`
- Unit strings: `"5.2 kg"` (future support)

---

### **Section 3: Visualizations**

#### **Visualization 1: Top Models Bar Chart**
Shows the 15 highest-emission models by name and emissions value.

**Use Case**: Identify which models to avoid for eco-conscious deployments

---

#### **Visualization 2: Distribution Histogram**

**Linear Scale Option**
- Shows actual distribution
- Best for data with small variance

**Log Scale Option (Recommended)**
- Better for wide emission ranges
- Reveals distribution patterns across orders of magnitude

---

#### **Visualization 3: Combined View**
Bar chart + histogram side-by-side for comprehensive analysis.

---

#### **Visualization 4: Emission Categories**
Classifies models into 5 tiers:

| Category | Range | Color |
|----------|-------|-------|
| Low | <10 kg | 🟢 Green |
| Medium | 10-100 kg | 🟡 Yellow |
| High | 100-1K kg | 🟠 Orange |
| Very High | 1K-10K kg | 🔴 Red |
| Extreme | >10K kg | 🟣 Purple |

---

## 📊 Expected Outputs

All files saved to `outputs/`:

```
outputs/
├── co2_emissions_latest.csv              # Clean dataset
├── co2_emissions_bar_chart.png           # Top 15 models
├── co2_emissions_histogram_linear.png    # Linear distribution
├── co2_emissions_histogram_log.png       # Log distribution
├── co2_emissions_histogram_comparison.png # Dual view
└── co2_emissions_categories.png          # Tier breakdown
```

---

## 🔍 Interpreting Results

### **Key Metrics**

| Metric | Interpretation |
|--------|---|
| **Mean CO2** | Average emissions across all models |
| **Median CO2** | Middle point (robust to outliers) |
| **Mode** | Most common emission range |

### **What to Look For**

1. **Bimodality** — Two peaks suggest different model size clusters
2. **Long Tail** — Few extremely large emitters (large LLMs)
3. **Skewness** — Distribution shifted toward low emissions (good!)

---

## 💡 Real-World Applications

### **Use Case 1: Model Selection**
```
Problem: Choosing between BERT vs. RoBERTa
Solution: Compare CO2 emissions + accuracy trade-off
```

### **Use Case 2: Distillation ROI**
```
Problem: Is model distillation worth the effort?
Solution: DistilBERT = 70% less CO2 than BERT
```

### **Use Case 3: Carbon Budget**
```
Problem: Deploy within carbon budget
Solution: 5x DistilBERT OR 1x RoBERTa
```

---

## ⚠️ Limitations & Caveats

1. **Incomplete Data**: Only ~2-5% of HF Hub models report CO2
2. **Reported vs. Estimated**: Reported values from model cards (more accurate)
3. **Training Only**: Includes training emissions, not inference
4. **Hardware Assumptions**: Uses global average electricity
5. **Historical Snapshot**: Data is from specific date

---

## 📈 Next Steps

1. **Explore the data**: Filter by task, author, emission range
2. **Create custom visualizations**: Modify colors, add metrics
3. **Prepare for Phase 2**: Read about qualitative metrics

---

**Last Updated**: January 2025  
**Notebook Status**: Stable (Phase 1) ✅
