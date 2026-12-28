# Data Architecture

## Overview

The platform follows a layered data engineering architecture.

## Architecture Layers

### 1. Source Layer
Contains fictional regional ERP and operational data sources.

### 2. Ingestion Layer
Responsible for bringing source data into the data platform.

### 3. Transformation Layer
SQL and Python are used to clean, standardize and transform incoming data.

### 4. Data Model Layer
Contains standardized order, invoice and product entities.

### 5. Analytics Layer
Provides curated datasets for business reporting and analysis.

## Data Flow

Source Systems → Ingestion → Transformation → Data Validation → Curated Data → Power BI

Note: This is an anonymized conceptual architecture for portfolio demonstration purposes.
