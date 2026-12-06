# PesaPap Growth Analytics

**PLP Data Analytics – Week 7 Project**

An end-to-end data analytics project focused on customer segmentation, product performance, and A/B testing to identify growth opportunities for PesaPap, a digital financial services platform.

## 1. Business Problem

PesaPap needs to understand customer behaviour, identify its most valuable products, and improve customer engagement and conversion.

Without proper analysis of transaction and customer data, it can be difficult to identify inactive customers, understand which services contribute most to revenue, and determine whether product changes improve conversion.

This project uses data analytics to answer the following business questions:

- Which customer segments require retention and reactivation strategies?
- Which products contribute the largest share of revenue?
- How do conversion rates compare between A/B experiment groups?
- What actions can improve customer engagement and business growth?

The goal is to transform transaction data into actionable insights that support informed business decisions.

## 2. Key Findings

### Customer Segmentation (RFM Analysis)

A total of 2,943 customers were analysed using Recency, Frequency, and Monetary (RFM) analysis.

| Customer Segment | Customers | Percentage |
|---|---:|---:|
| Needs Attention | 1,468 | 49.88% |
| Champions | 628 | 21.34% |
| At Risk | 297 | 10.09% |
| New Customers | 298 | 10.13% |
| Loyal Customers | 252 | 8.56% |

**Insight:** Nearly half of the analysed customers belong to the Needs Attention segment, presenting an opportunity for targeted reactivation and retention campaigns.

### Product Performance

| Product | Revenue Share |
|---|---:|
| Send Money | 35.29% |
| Airtime | 29.46% |
| Bill Pay | 20.18% |
| Merchant Pay | 15.07% |

**Insight:** Send Money contributes the largest share of product revenue, followed by Airtime.

### A/B Testing

The experiment compared conversion performance across 3,000 participants.

| Metric | Group A | Group B |
|---|---:|---:|
| Participants | 1,443 | 1,557 |
| Conversions | 151 | 215 |
| Conversion Rate | 10.46% | 13.81% |

**Statistical results:**

- Chi-square statistic: 7.8197
- Degrees of freedom: 1
- P-value: 0.005168
- Significance level: 0.05
- Absolute conversion difference: 3.34 percentage points
- Relative conversion lift: 31.96%

**Insight:** Group B recorded a higher observed conversion rate than Group A. The Chi-square test indicated a statistically significant association between experiment group and conversion outcome.

**Experiment validity warning:** A sample-ratio-mismatch test returned a p-value of 0.0374, indicating a significant deviation from the expected 50/50 group allocation. The assignment process, eligibility criteria, and tracking should be investigated before recommending a rollout.

### Additional Data Quality Finding

The analysis identified 1,749 transactions recorded before customer signup. This requires further investigation because it may affect customer-level behavioural analysis.

### Business Recommendations

- Prioritise reactivation campaigns for the Needs Attention customer segment.
- Develop loyalty strategies for Champions and Loyal Customers.
- Promote Airtime, Bill Pay, and Merchant Pay to increase product adoption.
- Investigate the A/B experiment's sample-ratio mismatch before implementation.
- Improve data validation and continuously monitor business performance.

## 3. Tools and Technologies

| Tool | Application |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data cleaning and manipulation |
| SQL | Data querying and aggregation |
| SQLite | Database management |
| Jupyter Notebook | Exploratory data analysis |
| SciPy | Statistical hypothesis testing |
| Matplotlib | Data visualization |
| Looker Studio | Interactive dashboard development |
| Excel / OpenPyXL | Stakeholder reporting |

## 4. Repository Structure

```text
plp-capstone-b-getrude-cheptoo/
│
├── data/
│   ├── README.md
│   ├── generate_data.py
│   ├── users.csv
│   ├── transactions.csv
│   └── experiment.csv
│
├── src/
│   └── cleaning.py
│
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
│
├── sql/
│   └── queries.sql
│
├── reports/
│   ├── executive_summary.md
│   ├── visual_report.pdf
│   ├── slides.pdf
│   └── stakeholder_summary.xlsx
│
├── README.md
├── requirements.txt
└── .gitignore
```

*Note: Update this structure if your actual repository contains additional folders or uses different filenames.*

## 5. How to Run the Project

### Prerequisites

- Python 3.10 or later
- Git
- Jupyter Notebook

### Step 1: Clone the repository

```bash
git clone https://github.com/Gettie1/plp-capstone-b-getrude-cheptoo.git
```

### Step 2: Navigate to the project directory

```bash
cd plp-da-a7-pesapap-growth-analytics
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Generate the dataset

```bash
python generate_data.py
```

*If the generated database is already available, you can use it without regenerating the data.*

### Step 6: Launch Jupyter Notebook

```bash
jupyter notebook
```

Open `03_analysis.ipynb` and run the cells sequentially to reproduce the analysis.

## 6. Dashboard Link

The project includes an interactive Looker Studio dashboard developed to communicate the analytical findings.

**View the dashboard:** [Looker Studio dashboard URL](https://datastudio.google.com/reporting/ad42ada5-1bf3-4783-8916-7a4b228ee3d5)

The dashboard enables stakeholders to explore customer segmentation, product performance, and experiment results using interactive filters.

## 7. Author Details

**Name:** Getrude Cheptoo

**Programme:** PLP Data Analytics

**Project:** PesaPap Growth Analytics – Week 7

**GitHub:** [Gettie1](https://github.com/Gettie1)

---

*This project demonstrates the application of SQL, Python, statistical analysis, and data visualization to solve business problems and support data-driven decision-making.*