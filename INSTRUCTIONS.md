# 📋 ApexPlanet Data Wrangling - Setup & Execution Instructions

## ⚠️ IMPORTANT: Dataset Placement

**Before running the project, you MUST place the dataset file in the correct location:**

1. Locate your dataset file: `ApexPlanet_DataAnalytics_Dataset.xlsx`
2. Place it in: `data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx`

---

## 🚀 Quick Start Guide

### Step 1: Verify Project Structure

Ensure your directory structure looks like this:

```
ApexPlanet-Data-Wrangling/
├── data/
│   └── raw/
│       └── ApexPlanet_DataAnalytics_Dataset.xlsx  ← PLACE YOUR DATASET HERE
├── notebooks/
│   └── data_immersion_and_wrangling.ipynb
├── scripts/
│   └── data_cleaning.py
└── requirements.txt
```

### Step 2: Install Dependencies

Open a terminal in the project root directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- pandas
- numpy
- matplotlib
- seaborn
- openpyxl
- jupyter
- notebook

### Step 3: Run the Data Cleaning Script

Execute the main Python script:

```bash
python scripts/data_cleaning.py
```

**Expected Output:**
- Console output showing all data wrangling steps
- Generated files in `reports/` folder
- Generated visualizations in `visualizations/` folder
- Cleaned dataset in `data/processed/` folder

### Step 4: Run the Jupyter Notebook

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Then:
1. Navigate to `notebooks/data_immersion_and_wrangling.ipynb`
2. Click "Run All" or execute cells sequentially
3. Review the detailed analysis and visualizations

---

## 📊 Expected Outputs

After successful execution, you should have:

### In `reports/` folder:
- ✅ `data_dictionary.xlsx` - Comprehensive column documentation
- ✅ `data_quality_report.md` - Quality assessment findings
- ✅ `cleaning_summary.md` - Cleaning operations summary

### In `visualizations/` folder:
- ✅ `missing_values.png` - Missing data visualization
- ✅ `numerical_distributions.png` - Distribution plots
- ✅ `outlier_analysis.png` - Outlier detection boxplots

### In `data/processed/` folder:
- ✅ `cleaned_sales_dataset.csv` - Final cleaned dataset

---

## 🔧 Troubleshooting

### Issue: "File not found" error

**Solution:**
- Verify the dataset is in `data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx`
- Check the file name matches exactly (case-sensitive)
- Ensure the Excel file has a sheet named `Sales_Dataset`

### Issue: Module import errors

**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Issue: Jupyter notebook won't start

**Solution:**
```bash
pip install --upgrade jupyter notebook
jupyter notebook --version
jupyter notebook
```

### Issue: Permission errors on Windows

**Solution:**
Run your terminal/command prompt as Administrator

---

## 📝 Verification Checklist

Before considering the project complete, verify:

- [ ] Dataset placed in `data/raw/` folder
- [ ] All dependencies installed successfully
- [ ] Python script executes without errors
- [ ] All reports generated in `reports/` folder
- [ ] All visualizations saved in `visualizations/` folder
- [ ] Cleaned dataset created in `data/processed/` folder
- [ ] Jupyter notebook runs all cells successfully
- [ ] README.md accurately reflects your project

---

## 🎯 GitHub Submission Checklist

Before pushing to GitHub:

- [ ] Remove any sensitive information
- [ ] Verify `.gitignore` is working correctly
- [ ] Test that someone else can clone and run your project
- [ ] Update README.md with actual statistics from your data
- [ ] Add your contact information to README.md
- [ ] Ensure all visualizations are generated
- [ ] Verify all code runs from top to bottom without errors

---

## 📧 Need Help?

If you encounter issues:

1. Check the error message carefully
2. Verify dataset placement and format
3. Ensure all dependencies are installed
4. Check Python version (3.11+ recommended)
5. Review the code comments for guidance

---

## ✅ Success Indicators

Your project is ready for submission when:

1. ✅ Python script completes successfully
2. ✅ Jupyter notebook executes all cells
3. ✅ All deliverables are generated
4. ✅ Visualizations are clear and informative
5. ✅ Reports contain actual data insights
6. ✅ README is professional and complete
7. ✅ Code is well-commented and readable
8. ✅ Repository is clean and organized

---

## 🎓 Learning Outcomes

After completing this project, you will understand:

- ✅ How to assess data quality systematically
- ✅ When and how to handle missing values
- ✅ How to detect and handle duplicates
- ✅ Outlier detection and treatment decisions
- ✅ Feature engineering from existing data
- ✅ Professional data documentation practices
- ✅ Python and Pandas for data wrangling
- ✅ Creating reproducible data pipelines

---

**Good luck with your project! 🚀**
