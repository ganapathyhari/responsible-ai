# Contributing to Responsible AI

Thank you for interest in this project! We're building transparent, ethical AI tools together.

---

## 🎯 Code of Conduct

- Be respectful and inclusive
- Give credit to all contributors
- Focus on the mission: responsible AI
- Assume good intent

---

## 🤔 How Can You Contribute?

### **Code Contributions**

#### **Phase 1 (Closed)** ✅
Environmental foundation — currently complete

#### **Phase 2 (Open)** 🚧
Help with qualitative metrics:

- [ ] **Data Collection**: Scrape accuracy/precision/recall from model cards
  - PR: Fork → `src/metrics_calculator.py` → Submit
  - Tests: Add to `tests/test_metrics_calculator.py`

- [ ] **Data Cleaning**: Handle missing values, outliers
  - PR: Enhance `extract_metric_value()` function
  - Edge cases: Handle percentages, ranges, textual data

- [ ] **Visualization**: Performance metric charts
  - Files: `src/visualization.py`
  - Coordinate: Color schemes, style consistency

- [ ] **Testing**: Unit & integration tests
  - Directory: `tests/`
  - Coverage target: >80%

#### **Phase 3 (Roadmap)** 📋
Will open in Q3 2025

---

### **Non-Code Contributions**

- 📝 **Documentation**: Fix typos, clarify methodology
- 💬 **Issues**: Report bugs, suggest features
- 🔍 **Feedback**: Test notebooks, report errors
- 📊 **Research**: Find papers, share insights
- 🎨 **Design**: Improve visualizations

---

## 🚀 Getting Started

### **1. Fork & Clone**

```bash
# Fork on GitHub (click "Fork" button)
git clone https://github.com/YOUR_USERNAME/responsible-ai.git
cd responsible-ai
```

### **2. Create Branch**

```bash
git checkout -b feature/your-feature-name
# Example: feature/add-precision-metric
```

### **3. Set Up Environment**

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# or: venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

### **4. Make Changes**

Follow coding standards:
- **Style**: PEP 8
- **Types**: Add type hints
- **Docstrings**: Google-style format
- **Tests**: Add before/after examples

### **5. Test Locally**

```bash
# Run tests
pytest tests/ -v
```

### **6. Commit & Push**

```bash
git add src/
git commit -m "Add precision metric extraction"
git push origin feature/your-feature-name
```

### **7. Submit PR**

- Go to GitHub → "Pull requests" → "New pull request"
- Fill template with:
  - **What**: Description of changes
  - **Why**: Problem you're solving
  - **How**: Implementation approach
  - **Tests**: What you tested

---

## 📋 PR Checklist

Before submitting, ensure:

- [ ] **Code works**: Local testing passes
- [ ] **Tests added**: New functionality has tests
- [ ] **Docs updated**: Docstrings, READMEs if needed
- [ ] **No conflicts**: Rebased on `main`
- [ ] **Commit messages clear**: Descriptive + concise

---

## 🗂️ Project Structure

```
responsible-ai/
├── src/
│   ├── data_collection.py      # Phase 1: HF Hub scraping
│   ├── co2_estimator.py        # Phase 1: Emissions calculation
│   ├── visualization.py        # Shared chart utilities
│   └── metrics_calculator.py   # Phase 2: Accuracy/precision/recall
│
├── notebooks/
│   ├── co2_emissions_tracker.ipynb         # Phase 1 ✅
│   └── qualitative_metrics.ipynb           # Phase 2 🚧
│
├── tests/
│   ├── test_data_collection.py
│   ├── test_co2_estimator.py
│   └── test_visualization.py
│
└── docs/
    ├── METHODOLOGY.md
    ├── ROADMAP.md
    └── FUTURE_ENHANCEMENTS.md
```

---

## 💡 Design Decisions

### **Why Three Phases?**

1. **Environmental first** — Simpler data, more available
2. **Add qualitative next** — Natural second dimension
3. **Unified score last** — Requires both dimensions

### **Why Hugging Face Hub?**

- Largest open model repository
- Standardized model cards
- Rich metadata + community
- Transparency-friendly

---

## 📞 Getting Help

- 💬 GitHub Discussions (general questions)
- 🔍 Issues (bugs/features)
- 📚 Check existing docs first!

---

**Thank you for contributing to Responsible AI!** 🌱

Your work makes AI more transparent and ethical.

---

**Last Updated**: January 2025
