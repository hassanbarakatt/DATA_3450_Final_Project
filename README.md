# Telecom Customer Churn — Statistical Analysis Project

This repository contains a statistics-focused data analysis project that explores
customer churn in the telecom sector. The objective is to determine whether churn
is associated with measurable differences in customer characteristics using
descriptive statistics, distributional analysis, and basic hypothesis testing.

The project follows the **Q–M–R–I** structure (Question, Methodology, Results,
Interpretation) as outlined in the course guidelines.

---

## Research Question

**Is customer churn associated with differences in customer characteristics,
particularly subscription length?**

Additional variables explored include:
- Tariff Plan
- Age
- Customer Value

---

## Dataset

The analysis uses a telecom customer dataset containing approximately 3,000
customers and multiple behavioral and demographic features.

- **Target variable:** `Churn`  
  - `0` = customer retained  
  - `1` = customer churned  

### Data Quality

The raw dataset contains some unrealistic values (e.g., negative ages and negative
subscription lengths). To ensure valid statistical analysis, transparent and
rule-based data cleaning is applied before analysis.

---

## Methodology

The analysis consists of the following steps:

1. Load and clean the raw dataset
2. Remove or correct unrealistic values based on domain constraints
3. Separate churned and non-churned customers
4. Compare distributions using:
   - Histograms
   - Boxplots
   - Cumulative Distribution Functions (CDFs)
5. Compute summary statistics (mean, median, spread)
6. Perform a simple two-sample hypothesis test on subscription length

This approach focuses on **association rather than causation** and emphasizes
statistical reasoning over predictive modeling.

---

## Key Findings

- Churned customers tend to have **shorter subscription lengths**
- Churn rates differ noticeably by **tariff plan**
- **Younger customers** exhibit higher churn rates
- **Lower-value customers** are more likely to churn
- Long-tenure, high-value customers show stronger retention

---

## Interpretation

The results suggest that churn risk is highest early in the customer lifecycle,
highlighting the importance of early engagement and onboarding strategies.
While the findings do not imply causation, they demonstrate how statistical
analysis can identify customer segments with elevated churn risk.

---

## Project Structure

```
├── data/
│   └── Customer_churn_raw.csv
├── notebooks/
│   └── Customer_Churn_Stats_Project.ipynb
├── src/
│   └── cleaning.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How to Run

```bash
pip install -r requirements.txt
cd notebooks
jupyter notebook
```

Open `Customer_Churn_Stats_Project.ipynb` and run the notebook from top to bottom.

---

## Notes

- The analysis prioritizes clarity, correctness, and statistical justification
- All data-cleaning steps are explicitly documented for transparency
- The notebook is intended to be read sequentially from start to finish

---

## Author

Hassan Barakat
