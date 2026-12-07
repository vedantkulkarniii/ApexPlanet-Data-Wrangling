# ⚡ Quick Start Guide
## ApexPlanet Data Wrangling - Task 1

**Get your project running in 5 minutes!**

---

## 🚨 BEFORE YOU START

**YOU MUST HAVE:**
- ✅ Python 3.11 or higher installed
- ✅ The dataset file: `ApexPlanet_DataAnalytics_Dataset.xlsx`

---

## 📍 Step 1: Place Your Dataset (30 seconds)

**Copy your Excel file here:**
```
data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx
```

**Verify it's correct:**
- File name matches exactly: `ApexPlanet_DataAnalytics_Dataset.xlsx`
- Located in: `data/raw/` folder
- Contains sheet named: `Sales_Dataset`

---

## 📦 Step 2: Install Dependencies (1 minute)

**Open terminal in project root and run:**

```bash
pip install -r requirements.txt
```

**You should see:**
```
Successfully installed pandas-2.1.4 numpy-1.26.3 matplotlib-3.8.2 seaborn-0.13.1 openpyxl-3.1.2 jupyter-1.0.0
```

---

## 🚀 Step 3: Run the Python Script (2 minutes)

```bash
python scripts/data_cleaning.py
```

**Expected output:**
```
================================================================================
APEXPLANET DATA ANALYTICS INTERNSHIP
TASK 1: DATA IMMERSION & WRANGLING
================================================================================

[... detailed logs ...]

================================================================================
DATA WRANGLING PROCESS COMPLETED SUCCESSFULLY!
================================================================================

✓ All deliverables generated:
  - Data Dictionary: reports/data_dictionary.xlsx
  - Data Quality Report: reports/data_quality_report.md
  - Cleaning Summary: reports/cleaning_summary.md
  - Cleaned Dataset: data/processed/cleaned_sales_dataset.csv
  - Visualizations: visualizations/

✓ Ready for GitHub submission!
```

---

## 📓 Step 4: Run Jupyter Notebook (1 minute)

```bash
jupyter notebook
```

**Then:**
1. Navigate to `notebooks/data_immersion_and_wrangling.ipynb`
2. Click **"Kernel"** → **"Restart & Run All"**
3. Wait for all cells to execute
4. Review the complete analysis

---

## ✅ Step 5: Verify Outputs (30 seconds)

**Check these folders contain files:**

```bash
# Windows
dir reports
dir visualizations
dir data\processed

# Mac/Linux
ls reports
ls visualizations
ls data/processed
```

**You should see:**
- `reports/` - 3 files (data_dictionary.xlsx, 2 markdown reports)
- `visualizations/` - 3 PNG images
- `data/processed/` - 1 CSV file

---

## 🎯 Step 6: Review Key Files

### 1. Cleaned Dataset
**Location:** `data/processed/cleaned_sales_dataset.csv`

**Check:**
- Opens in Excel/text editor
- Has more columns than original (new features added)
- No missing values

### 2. Data Dictionary
**Location:** `reports/data_dictionary.xlsx`

**Check:**
- Opens in Excel
- Has 7 columns
- Documents all 12 original columns

### 3. Visualizations
**Location:** `visualizations/`

**Check:**
- `missing_values.png` - Shows missing data
- `numerical_distributions.png` - Shows 4 histograms
- `outlier_analysis.png` - Shows 4 boxplots

---

## 🔍 Troubleshooting

### ❌ Error: "File not found"

**Solution:**
```
✓ Check dataset is in: data/raw/ApexPlanet_DataAnalytics_Dataset.xlsx
✓ Check file name spelling (case-sensitive)
✓ Verify you're running from project root directory
```

### ❌ Error: "No module named 'pandas'"

**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### ❌ Error: "Sheet 'Sales_Dataset' not found"

**Solution:**
```
✓ Open Excel file
✓ Verify sheet name is exactly: Sales_Dataset
✓ Rename if necessary
```

### ❌ Jupyter notebook won't start

**Solution:**
```bash
pip install --upgrade jupyter notebook
jupyter notebook --version
jupyter notebook
```

---

## 📝 Update README (Before GitHub submission)

After successful execution, update `README.md`:

**Find this section:**
```markdown
| Metric | Before | After | Change |
|--------|--------|-------|--------|
| Total Records | 1,000 | [Updated after execution] | - |
```

**Replace with actual numbers from your output.**

---

## 🐙 GitHub Submission

```bash
# Initialize repository
git init

# Add all files
git add .

# Commit
git commit -m "Complete Task 1: Data Immersion & Wrangling - ApexPlanet Internship"

# Add remote (replace with your repo URL)
git remote add origin https://github.com/vedantkulkarniii/ApexPlanet-Data-Wrangling.git

# Push
git branch -M main
git push -u origin main
```

---

## 🎥 LinkedIn Post

**After GitHub push, announce on LinkedIn:**

```
🎉 Just completed Task 1 of my Data Analytics Internship at ApexPlanet Software!

📊 Transformed raw sales data into analysis-ready format using Python & Pandas

Key achievements:
✅ Analyzed 1,000 transactions
✅ 100% data completeness achieved
✅ Created 5+ new features
✅ Professional documentation

🔗 GitHub: [Your Link]

#DataAnalytics #Python #Pandas #Internship
```

---

## ✅ Success Checklist

Your project is ready when:

- [ ] ✅ Python script runs without errors
- [ ] ✅ All files generated in reports/
- [ ] ✅ All images generated in visualizations/
- [ ] ✅ Cleaned CSV created in data/processed/
- [ ] ✅ Jupyter notebook executes fully
- [ ] ✅ README updated with actual statistics
- [ ] ✅ Pushed to GitHub successfully
- [ ] ✅ You understand every line of code

---

## 🆘 Still Need Help?

**Read these files in order:**
1. `INSTRUCTIONS.md` - Detailed setup guide
2. `PROJECT_SUMMARY.md` - Complete project overview
3. `GITHUB_SUBMISSION_CHECKLIST.md` - Submission checklist

**Check the code:**
- `scripts/data_cleaning.py` - Main script with comments
- `notebooks/data_immersion_and_wrangling.ipynb` - Detailed notebook

---

## ⏱️ Time Estimate

**Total time to complete: ~10 minutes**

- Dataset placement: 30 seconds
- Install dependencies: 1 minute
- Run Python script: 2 minutes
- Run Jupyter notebook: 1 minute
- Verify outputs: 30 seconds
- Review files: 2 minutes
- Update README: 2 minutes
- GitHub push: 1 minute

---

## 🎯 Next Steps After Completion

1. ✅ Submit to ApexPlanet internship coordinator
2. ✅ Post announcement on LinkedIn
3. ✅ Add to your resume
4. ✅ Prepare for interview questions
5. ✅ Start preparing for Task 2

---

## 🏆 You're Ready!

**Everything is set up. Just:**
1. Place dataset
2. Run commands
3. Submit

**You've got this! 🚀**

---

**Questions? Check PROJECT_SUMMARY.md for comprehensive details.**
