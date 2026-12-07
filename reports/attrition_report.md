# Employee Attrition Analysis – IBM HR Dataset

> **Status:** Draft · **Author:** _TODO_ · **Date:** _TODO_

---

## 1. Executive Summary
_Write this last. 4–6 sentences a manager can read in 30 seconds._

- [ ] Overall attrition rate (e.g. 237 of 1,470 employees, 16.1%)
- [ ] Top 3 drivers of attrition (one line each)
- [ ] Model result in one line (e.g. "the model identifies X% of leavers")
- [ ] Top recommendation

---

## 2. Business Question & Scope
- [ ] Why attrition matters (cost of replacing an employee, loss of experience)
- [ ] Questions this report answers:
  1. Who is most likely to leave? *(EDA, section 5)*
  2. Which factors are most strongly associated with attrition? *(EDA, section 5)*
  3. Can we predict it? *(model, section 6)*
  4. What should we do? *(recommendations, section 7)*
- [ ] Out of scope / limitations (fictional IBM dataset, one point in time, no exit reasons)

---

## 3. Data
- [ ] Source: `data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv`
- [ ] Size: 1,470 employees × 35 columns
- [ ] Target: `Attrition` (Yes / No), class balance 84% / 16%
- [ ] Feature groups (table):

| Group | Columns |
|---|---|
| Demographics | Age, Gender, MaritalStatus, Education, EducationField, DistanceFromHome |
| Job | Department, JobRole, JobLevel, BusinessTravel, OverTime |
| Pay | MonthlyIncome, HourlyRate, DailyRate, MonthlyRate, PercentSalaryHike, StockOptionLevel |
| Tenure | TotalWorkingYears, YearsAtCompany, YearsInCurrentRole, YearsSinceLastPromotion, YearsWithCurrManager, NumCompaniesWorked |
| Satisfaction | JobSatisfaction, EnvironmentSatisfaction, RelationshipSatisfaction, WorkLifeBalance, JobInvolvement, PerformanceRating |

---

## 4. Data Preparation
- [ ] Missing values / duplicates check (result: …)
- [ ] Dropped constant / ID columns: `EmployeeCount`, `StandardHours`, `Over18`, `EmployeeNumber`
- [ ] Encoding: `Attrition`, `OverTime`, `Gender` → 1/0; one-hot for other categoricals
- [ ] New features: `age_band`, … (list any others)
- [ ] Scaling (if used for the model)

---

## 5. Exploratory Analysis

### 5.1 Overall Attrition
- [ ] Chart: waffle chart – stayed vs left (1 icon = 1%)
- [ ] Insight: …

### 5.2 Feature Screening
- [ ] Table: correlation of numeric features with attrition (top 10)
- [ ] Table: attrition rate gap per categorical feature
- [ ] Chart: correlation heatmap of the top features (shows the "seniority" overlap)
- [ ] Insight: which features were shortlisted and why

### 5.3 Demographics
- [x] Chart: waffle chart – attrition by gender (person / person-dress icons) → `figures/demo_gender_waffle.png`
- [x] Chart: stacked bar – attrition by age band, with % labels → `figures/demo_age_band.png`
- [x] Chart: attrition rate by MaritalStatus → `figures/demo_marital_status.png`
- [ ] Insight: …

### 5.4 Work Conditions
- [ ] Chart: attrition rate with vs without OverTime
- [ ] Chart: attrition rate by BusinessTravel
- [ ] Chart: attrition rate by JobRole (sorted bar)
- [ ] Insight: …

### 5.5 Pay & Career Stage
- [x] Chart: scatter – Age vs MonthlyIncome, colored by attrition, overtime as marker → `figures/pay_age_income.png`
- [x] Chart: scatter – TotalWorkingYears vs MonthlyIncome → `figures/pay_experience_income.png`
- [x] Chart: strip plot – HourlyRate by attrition (shows it is **not** a driver) → `figures/pay_hourly_rate.png`
- [ ] Insight: …

### 5.6 Tenure & Management
- [x] Chart: scatter – YearsAtCompany vs YearsWithCurrManager → `figures/tenure_company_manager.png`
- [x] Chart: attrition rate by YearsSinceLastPromotion band → `figures/tenure_promotion.png`
- [ ] Insight: …

### 5.7 Satisfaction
- [x] Chart: attrition rate by JobSatisfaction / EnvironmentSatisfaction / WorkLifeBalance (1–4) → `figures/satisfaction.png`
- [ ] Insight: …

### 5.8 EDA Key Findings

**Context:** 237 of 1,470 employees left (**16.1%**, about 1 in 6). Attrition is far from even: some groups lose 25–50% of their people, others under 5%. The problem is concentrated, so it can be targeted.

**Q1. Who is most likely to leave?**
- **Early-career, junior employees.** Employees in their first 2 years at the company leave at 29.8%, those with 0–3 years of total experience at 38.2%, and job level 1 at 26.3% (vs 4.7% at level 4). They are typically under 30 (26.2%) and on lower pay.
- **Employees working overtime:** 30.5%, about 3× those who don't (10.4%).
- **Unhappy or overstretched employees:** those giving the lowest score for work-life balance (31.2%), environment satisfaction (25.4%) or job satisfaction (22.8%).
- **Certain roles and life situations:** Sales Representatives (39.8%), Laboratory Technicians (23.9%), frequent business travellers (24.9%) and single employees (25.5%).
- **Highest-risk profile: overtime on top of early career.** Overtime plus job level 1 (52.6%, n=156), age under 30 (53.2%, n=94) or being single (49.6%, n=131) means roughly a **1-in-2 chance of leaving**.

**Q2. Which factors are most strongly associated with attrition?**

Ranked by the gap in attrition rate between the highest- and lowest-risk groups, and checked against the model's permutation importance (section 6):

| Rank | Factor | Highest-risk group | Lowest-risk group | Strength |
|---|---|---|---|---|
| 1 | **Overtime** | Overtime 30.5% | No overtime 10.4% | Strongest, and #1 in the model by far |
| 2 | **Career stage** (job level, experience, tenure, age, income) | 0–3 yrs experience 38.2% | Job level 4: 4.7% | Strong. These columns overlap heavily, so count them as **one** factor |
| 3 | **Satisfaction & work-life balance** | Bad work-life balance 31.2% | Very high job satisfaction 11.3% | Moderate. Risk sits in the lowest score only. Job satisfaction is #2 in the model |
| 4 | **Job context** (role, travel, marital status) | Sales Rep 39.8%, frequent travel 24.9%, single 25.5% | Research Director 2.5%, non-travel 8.0%, divorced 10.1% | Moderate. Partly overlaps with career stage (junior roles, younger and single staff) |
| 5 | **Career movement** (previous employers, promotion wait) | 5+ previous employers 21.8% | 2–4 employers 11.0% | Weaker. #3–4 in the model. Promotion wait matters only for staff with 3+ years (17.0% vs 12.0% avg) |
| — | **Not associated:** gender, hourly / daily / monthly rate | Male 17.0% | Female 14.8% | Little or no difference |

**In short:** overtime is the clearest single lever. Career stage defines *who* is at risk. Low satisfaction and work-life balance mark the employees within each group who are about to leave.

_All figures are associations in observational (synthetic) data, not proven causes. Section 6 tests which of them still matter when considered together._

---

## 6. Predictive Model
_Source: `notebooks/Modeling.ipynb`, saved model `models/attrition_model.joblib`_

- [ ] Approach: train/test split, handling class imbalance (class weights / SMOTE)
- [ ] Models compared (table):

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Logistic Regression | | | | | |
| Random Forest | | | | | |
| … | | | | | |

- [ ] Why recall on "Left" matters more than accuracy (84% accuracy = predicting "No" for everyone)
- [ ] Chart: confusion matrix of the final model
- [ ] Chart: ROC curve
- [ ] Chart: feature importance / coefficients (top 10)
- [ ] Insight: do the model's top features match the EDA findings?

---

## 7. Recommendations
_Link each recommendation to a finding._

| Finding | Recommendation | Expected impact |
|---|---|---|
| Overtime triples attrition | … | … |
| Early-career, low-income employees leave most | … | … |
| New employees with new managers leave | … | … |
| … | … | … |

---

## 8. Limitations & Next Steps
- [ ] Limitations (dataset size, correlation ≠ causation, no time dimension)
- [ ] Next steps (exit-interview data, monitoring dashboard, retrain schedule)

---

## Appendix
- [ ] Full correlation table
- [ ] Data dictionary (codes for Education, satisfaction scales 1–4, etc.)
- [ ] Additional charts not used in the main report
