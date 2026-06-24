
# Causal Heterogeneous Graph Fraud Detection in Procurement

## Overview
This project studies fraud detection in public procurement using:
- heterogeneous entity graphs (vendors, agencies, contracts)
- causal inference signals (treatment effect of abnormal payments)
- machine learning + interpretable risk scoring

## Quick Start
```bash
pip install -r requirements.txt
python experiments/run_experiment.py
```

## Methods
- Rule-based anomaly baseline
- Random Forest risk model
- Causal uplift-based fraud scoring

## Output
- Fraud detection metrics
- causal risk uplift estimates
