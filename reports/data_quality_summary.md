# Data Quality Summary

**Project:** MP219 – College Canteen Lunch Rush Prediction  
**Group ID:** G194  
**Role:** Data Lead

## 1. Dataset Overview

| Dataset | Records |
|---|---:|
| Original training dataset | 1030 |
| Cleaned training dataset | 1000 |
| Later dataset | 300 |
| Holdout dataset | 250 |

## 2. Data Quality Findings

| Data Issue | Findings | Corrective Action |
|---|---|---|
| Data leakage | Not detected | No column removed for leakage |
| Unit mixup | B-Block queue time recorded in seconds | Divided by 60 |
| Sentinel values | 34 temperature values recorded as 999 | Replaced with NaN |
| Duplicate rows | 30 duplicate records | Removed duplicates |
| Stuck sensor | Not detected | No correction required |
| Target typos | 15 incorrect values after deduplication | Divided by 10 |
| Spelling variants | 18 variants of day type | Standardized into 3 categories |

## 3. Data Cleaning

The cleaning pipeline removes duplicate records, corrects inconsistent units, handles invalid temperature values, corrects target errors and standardizes categorical values.

Missing temperature values are retained as NaN for imputation during model training to avoid data leakage.

## 4. Data Version Control

DVC is used to track the training and later datasets. Dataset metadata is maintained in Git, while the original datasets are preserved without modification.

## 5. Final Validation

- Cleaned training records: 1000
- Remaining duplicate records: 0
- Remaining temperature sentinel values: 0
- Remaining target typos: 0
- Missing temperature values: 34
- Standardized day categories: weekday, saturday and holiday

## 6. Conclusion

The identified data-quality issues were corrected, and the cleaned training dataset was prepared for the model development stage.