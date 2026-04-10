# HCMI-CMDC Molecular Medicine Research Project

## 🔬 Project Overview
This repository contains a complete multi-omic analysis platform integrating genomics and imaging data for cancer research.

## 📊 Dataset
- **Cohort Size:** 200 HCMI-CMDC samples
- **Total Mutations:** 1,069 across 30 cancer genes
- **Imaging Features:** Cell count, size, pleomorphism, mitotic rate

## 🎯 Key Findings
- **Top Mutated Genes:** TP53 (46.5%), KRAS (26.5%), EGFR (17.5%)
- **Targetable Patients:** 78/200 (39%) eligible for targeted therapy
- **Genomics-Imaging Correlation:** r = 0.607 (strong positive)

## 📁 Repository Contents
| File | Description |
|------|-------------|
| `integrated_patient_risk_scores.csv` | Complete risk assessment for all patients |
| `mutation_data.csv` | Full mutation landscape |
| `imaging_features.csv` | Morphological features per patient |
| `research_report.txt` | Comprehensive research summary |
| `priority_patients.csv` | High-risk patient list |
| `complete_research_dashboard.png` | Publication-ready figure |
| `integrated_molecular_analysis.png` | Detailed 9-panel analysis |

## 🔧 Methods
Integrated risk scores calculated as:
- **Genomic Risk (60%):** Mutation burden + high-risk gene mutations
- **Imaging Risk (40%):** Cell density + morphology + proliferation

## 💊 Clinical Applications
- Personalized treatment recommendations
- Clinical trial eligibility screening
- Risk stratification for patient management

## 📈 Results Summary
- **Low Risk:** 113 patients (56.5%)
- **Intermediate Risk:** 87 patients (43.5%)
- **Targeted Therapy Eligible:** 78 patients
- **Combination Therapy Candidates:** 26 patients

## 🚀 Quick Start
```python
import pandas as pd

# Load integrated results
results = pd.read_csv('integrated_patient_risk_scores.csv')
print(results.head())
```

## 📄 License
This project is for research purposes only.