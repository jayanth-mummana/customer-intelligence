# 🛍️ D2C Customer Intelligence & Retention Strategy

> **Project Overview & Business Objective**
> 
> This project delivers an end-to-end customer intelligence engine for a US-based Direct-to-Consumer (D2C) fashion brand. The core objective is to shift the brand away from expensive promotion dependency and toward a sustainable, organic customer retention model.

---

## 📂 Detailed Project Architecture

The repository is structured to separate data, processing logic, and business deliverables clearly:

```text
Customer_Intelligence/
│
├── data/                             # Data Storage Layer
│   ├── raw_dataset.csv               # Unprocessed raw transaction logs
│   ├── cleaned_dataset.csv           # Output of preprocessing script (SQL ready)
│   └── processed_dataset.csv         # Output of feature engineering (Segmentation ready)
│
├── database/                         # Relational Storage Layer
│   └── customer_intelligence.db      # Pre-compiled SQLite database file
│
├── scripts/                          # Python Processing Pipeline
│   ├── preprocessing.py              # Cleans data, formats columns, and builds base flags
│   ├── feature_engineering.py        # Computes business scoring and segments
│   └── database_push.py              # Automates table creation and schema insertion
│
├── sql/                              # Analytics & Query Layer
│   └── queries.sql                   # Production-ready business logic queries
│
├── dashboard/                        # Visual Intelligence Layer
│   └── Founder_Dashboard.pbix        # Interactive Power BI dashboard file
│
├── briefings/                        # Stakeholder Deliverables
│   ├── playbook.pdf                  # Promotion Sunset Plan & Recommendation
│   └── executive_summary.pdf         # Concise one-page executive summary
│
├── requirements.txt                  # Environment dependencies
└── README.md                         # Project documentation
```

## 🔄 Workflow Pipeline & Data Lifecycle

The project handles data systematically through an automated and reproducible lifecycle. Here is the step-by-step flow from raw data to visual intelligence:

* **📥 Raw Data Ingestion:** Starts with `raw_dataset.csv`.
* **🧹 Data Cleaning:** Processed through `preprocessing.py` ➔ Outputs `cleaned_dataset.csv`.
* **⚙️ Feature Engineering:** Processed through `feature_engineering.py` ➔ Outputs `processed_dataset.csv`.
* **🗄️ Database Integration:** Executed by `database_push.py` ➔ Generates the relational `customer_intelligence.db`.
* **🔍 Analytics & Logic:** Business rules applied via `queries.sql`.
* **📊 Visual Intelligence:** Final data fed into the Power BI Dashboard for stakeholder consumption.
