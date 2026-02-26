# Offer Performance Analysis

**Bayesian Smoothing & Geo-Normalized EPC Optimization**

---

## Overview

This project analyzes advertising offer performance using multi-table event data consisting of **click logs**, **conversion postbacks**, **offer metadata**, and **traffic source information**.

The objective is to estimate **stable and decision-relevant performance metrics** under conditions common in real-world ad systems:

* sparse conversions
* noisy traffic sources
* unequal geographic distribution
* cold-start offers

The analysis demonstrates how statistical smoothing and normalization improve offer ranking and traffic allocation decisions.

---

## Business Problem

Naïve performance metrics (e.g., raw Conversion Rate or EPC) often produce misleading rankings because:

* low-volume offers appear artificially strong,
* geographic traffic mixes distort comparisons,
* early-stage offers lack sufficient observations.

This project answers:

* Which offers truly perform best?
* How can unstable estimates be corrected?
* How should traffic be allocated under uncertainty?

---

## Dataset Description

The analysis integrates four relational datasets.

| Dataset       | Description                                                                   |
| ------------- | ----------------------------------------------------------------------------- |
| **Clicks**    | User click events with timestamps, offer IDs, source IDs, and geo information |
| **Postbacks** | Conversion events linked to clicks containing revenue information             |
| **Offers**    | Offer metadata such as payout and category                                    |
| **Sources**   | Traffic source characteristics                                                |

Sample datasets are included for reproducibility.
Original datasets are omitted for confidentiality.

---

## Analytical Workflow

```
Clicks ──┐
          ├── Data Cleaning & Validation
Postbacks ┘
                ↓
        Feature Engineering
                ↓
   Offer-Level Aggregation
                ↓
 Bayesian Smoothing & Stability Metrics
                ↓
 Geo Normalization
                ↓
     Performance Ranking
```

---

## Methodology

### 1. Data Cleaning & Validation

* Deduplication of click/postback events
* Timestamp consistency checks
* Missing-value handling
* Join validation across datasets

### 2. Feature Engineering

* Conversion Rate (CVR)
* Earnings per Click (EPC)
* Revenue aggregation
* Traffic volume metrics

### 3. Bayesian / Empirical Bayes Smoothing

Low-volume offers are adjusted using global priors to prevent inflated estimates.

Purpose:

* reduce variance,
* stabilize rankings,
* mitigate cold-start bias.

### 4. Geo Normalization

Performance metrics are normalized across geographic distributions to remove traffic-mix bias.

### 5. Stability Analysis

Coefficient of variation and volume-aware diagnostics identify unreliable offers.

---

## Key Findings

* Raw EPC rankings significantly overestimate low-volume offers.
* Bayesian smoothing produces more stable performance estimates.
* Geo normalization reduces systematic bias caused by uneven traffic distribution.
* Stable high-performing offers differ from naïve top performers.

---

## Repository Structure

```
offer-performance-analysis/
│
├── case-study_offer-performance.ipynb
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── sample_clicks.csv
│   ├── sample_postbacks.csv
│   ├── sample_offers.csv
│   └── sample_sources.csv
│
└── images/
```

---

## How to Run

### 1. Clone repository

```bash
git clone https://github.com/<your-username>/offer-performance-analysis.git
cd offer-performance-analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Launch notebook

```bash
jupyter notebook
```

Open:

```
case-study_offer-performance.ipynb
```