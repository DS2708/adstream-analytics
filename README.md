# AdStream Analytics

**An end-to-end advertising analytics lakehouse built using Apache Spark, PySpark, Databricks and Delta Lake.**

## Overview

AdStream Analytics is a data engineering project designed to build a scalable advertising analytics platform using real-world advertising interaction data from Criteo.

The project focuses on developing an end-to-end data pipeline that ingests raw advertising data, processes and transforms it using distributed computing, and produces analytical datasets for business intelligence and machine learning.

The objective is to demonstrate practical data engineering concepts including distributed processing, ETL/ELT pipelines, data quality, data modelling, performance optimisation and orchestration.

## Objectives

- Build an end-to-end data engineering pipeline using PySpark.
- Implement Medallion Architecture (Bronze, Silver and Gold).
- Process large-scale advertising interaction datasets.
- Implement data quality and validation frameworks.
- Develop analytical datasets using Spark SQL.
- Optimise distributed data processing.
- Integrate machine learning using Spark MLlib.
- Implement automated pipeline orchestration.

## Dataset

**Source:** Criteo Attribution Modeling Dataset

The dataset contains approximately 16.5 million advertising impression records collected over a 30-day period.

It includes information about:

- Advertising impressions
- User interactions
- Campaign identifiers
- Click activity
- Conversion events
- Attribution information
- Advertising costs
- Anonymised categorical features

Dataset source: [https://huggingface.co/datasets/criteo/criteo-attribution-dataset](https://huggingface.co/datasets/criteo/criteo-attribution-dataset)

The original dataset is stored separately in Databricks Unity Catalog Volumes and is not committed to this repository.

## Technology Stack

| Component              | Technology               |
| ---------------------- | ------------------------ |
| Programming            | Python                   |
| Distributed Processing | Apache Spark / PySpark   |
| Data Platform          | Databricks               |
| Storage Format         | Delta Lake               |
| Query Engine           | Spark SQL                |
| Data Architecture      | Medallion Architecture   |
| Version Control        | Git / GitHub             |
| Machine Learning       | Spark MLlib              |
| Orchestration          | Databricks Lakeflow Jobs |

## Architecture

The project follows a Medallion Architecture.

### Bronze Layer

- Ingest raw Criteo data.
- Preserve original source records.
- Store data in Delta format.
- Maintain ingestion metadata.

### Silver Layer

- Clean and standardise data.
- Handle missing and invalid values.
- Apply data type conversions.
- Validate data quality.
- Create derived features.

### Gold Layer

- Generate campaign-level analytical datasets.
- Calculate advertising performance metrics.
- Analyse clicks, conversions and attribution.
- Produce business-ready tables.

## Repository Structure

```text
adstream-analytics/
├── notebooks/
├── src/
│   ├── ingestion/
│   ├── transformations/
│   ├── analytics/
│   └── utils/
├── tests/
├── configs/
├── docs/
├── README.md
├── requirements.txt
└── .gitignore
```

## Project Roadmap

- [ ] GitHub repository initialisation
- [ ] Local development environment setup
- [ ] Criteo dataset acquisition
- [ ] Bronze layer ingestion
- [ ] Silver layer transformations
- [ ] Data quality validation
- [ ] Gold layer analytics
- [ ] Spark SQL implementation
- [ ] Performance optimisation
- [ ] Machine learning implementation
- [ ] Pipeline orchestration
- [ ] Automated testing
- [ ] Final documentation

## Development Environment

- Python 3
- VS Code
- Databricks Free Edition
- Unity Catalog Volumes
- Git and GitHub

## Getting Started

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/adstream-analytics.git
cd adstream-analytics
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure Databricks access and the appropriate Unity Catalog Volume before executing the pipeline.

## Data Usage and Licensing

The Criteo dataset is subject to its published CC BY-NC-SA 4.0 licensing terms. Consult the original dataset documentation before redistribution or commercial use.

## Project Status

Currently in the initial development and environment setup phase.

More documentation and implementation details will be added as the project progresses.
