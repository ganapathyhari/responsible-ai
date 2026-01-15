# CO2 Emissions Estimation Methodology

## 📐 Overview

This document explains how we estimate and interpret CO2 emissions for AI models.

---

## 1️⃣ CO2 Estimation Formula

### **Core Equation**

```
CO₂(kg) = [P(W) × H(hours) / 1000] × C(kg/kWh)
```

**Components:**

| Variable | Description | Unit | Typical Value |
|----------|-------------|------|---|
| **P** | Hardware power consumption | Watts | 70-400W |
| **H** | Model training duration | Hours | 100-100K+ hours |
| **C** | Electricity CO2 intensity | kg CO2/kWh | 0.475 (global avg) |

---

## 2️⃣ Hardware Power Consumption

**Common Hardware Power Ratings:**

| Hardware | Power (W) | Notes |
|----------|-----------|-------|
| T4 GPU | 70 | Mobile/edge deployments |
| V100 GPU | 300 | Standard for training |
| A100 GPU | 400 | Latest NVIDIA generation |
| TPU v3 | 250 | Google's custom hardware |
| TPU v4 | 350 | Newer TPU version |

---

## 3️⃣ Training Duration Estimation

**Heuristic**: ~1 hour per 10M parameters (for single V100)

```python
estimated_hours = num_parameters_millions / 10
```

**Examples:**
- BERT-base (110M): ~11,000 hours
- GPT-2 (1.5B): ~150,000 hours
- T5-base (220M): ~22,000 hours

---

## 4️⃣ Electricity CO2 Intensity

Grid electricity produces CO2 at varying rates by region.

**Global Average**: 0.475 kg CO2/kWh

**Regional Variations:**

| Region | CO2 Intensity | Notes |
|--------|---|---|
| **France** | 0.075 | Nuclear-heavy grid |
| **Denmark** | 0.120 | Renewable-heavy |
| **US Average** | 0.380 | Natural gas dominant |
| **Germany** | 0.350 | Coal + renewable mix |
| **China** | 0.600 | Coal-dependent |
| **India** | 0.650 | Coal-heavy |

---

## 5️⃣ Example Calculation

**BERT-base (110M parameters, V100)**

- Parameters: 110M
- Estimated training hours: 11,000 (110M / 10)
- V100 power: 300W
- CO2 intensity: 0.475 kg/kWh

```
CO₂ = (300 × 11,000 / 1000) × 0.475
    = 3,300 kWh × 0.475
    = 1,567.5 kg CO₂
```

(Note: Actual reported values may differ due to different hardware/training setups)

---

## 6️⃣ Reported vs. Estimated Values

### **Reported Values** ✅
- Directly from model card
- Based on actual hardware + billing records
- More accurate (±20% error)

### **Estimated Values** 📊
- Calculated using formula above
- Used when reported data unavailable
- Less precise (±100x error possible)

---

## 7️⃣ Inference vs. Training

### **Training Cost** (This Report)
One-time cost to teach the model

### **Inference Cost** (Not Included)
Recurring cost each time model is used

For popular models, inference emissions can exceed training!

---

## 8️⃣ References

### **Key Papers**

1. **Strubell et al. (2019)**: "Energy and Policy Considerations for Deep Learning in NLP"
   - https://arxiv.org/abs/1906.02243

2. **Patterson et al. (2021)**: "Carbon Emissions and Large Neural Network Training"
   - https://arxiv.org/abs/2104.10350

3. **Lacoste et al. (2019)**: "Quantifying the Carbon Emissions of Machine Learning"
   - https://arxiv.org/abs/1910.09700

### **Data Sources**

- [Hugging Face Model Cards](https://huggingface.co/docs/hub/model-cards)
- [Green Algorithms](https://www.green-algorithms.org/)
- [CodeCarbon](https://codecarbon.io/)
- [IEA Data](https://www.iea.org/)

---

## 9️⃣ Key Assumptions & Limitations

| Assumption | Impact | Mitigation |
|---|---|---|
| Linear parameter-to-hours scaling | ±100x error | Use reported values when available |
| Global avg electricity (0.475 kg/kWh) | ±50% regional error | Adjust for known training location |
| Peak power = sustained power | ±30% overestimate | Adjust for utilization (~85%) |
| Single-GPU training | ±200% for multi-GPU | Request author specifications |

---

**Last Updated**: January 2025  
**Methodology Version**: 1.0
