# 🌱 Smart Fertilizer Recommendation System

## System Architecture Documentation

### 1. Project Overview

The Smart Fertilizer Recommendation System is an
agricultural decision-support prototype designed to
analyze soil nutrient data and generate illustrative
fertilizer plans.

The initial implementation focuses on wheat and maize
in Germany.

The application combines:

- Soil nutrient classification
- Crop nutrient requirements
- Rule-based fertilizer calculations
- Rainfall-based adjustment logic
- Fertilizer quantity estimation
- Data visualization
- Fertilizer cost estimation

---

## 2. Technology Stack

### Frontend

- HTML5
- CSS3
- JavaScript
- Bootstrap
- Chart.js
- jsPDF

### Backend

- Node.js
- Express.js
- Axios

### Recommendation Engine

- Python
- FastAPI
- Pandas
- Rule-based calculation engine

### Deployment

- Docker
- Render
- GitHub

### Testing

- Pytest
- HTTPX
- GitHub Actions

---

## 3. System Components

### Component 1: AgriDash Frontend

The frontend provides an interactive dashboard.

Features include:

- Crop selection
- Soil nutrient inputs
- Rainfall input
- Soil classification display
- Nutrient deficit charts
- Fertilizer plan visualization
- Cost calculator
- PDF and CSV export

The frontend sends recommendation requests
to the Node.js backend.

### Component 2: Node.js Backend

The Node.js backend acts as an API gateway.

Responsibilities:

1. Receive frontend requests.
2. Forward recommendation requests to FastAPI.
3. Receive calculated results.
4. Return results to the frontend.

### Component 3: FastAPI Service

FastAPI exposes the Python recommendation engine
through REST endpoints.

Endpoints:

GET /health

POST /recommend

The service accepts soil and crop information and
returns structured JSON results.

### Component 4: Fertilizer Rule Engine

The engine contains:

- loader.py
- calculator.py
- optimizer.py
- weather_adjustment.py

Responsibilities:

1. Load agronomic reference data.
2. Classify soil nutrient levels.
3. Perform nutrient calculations.
4. Estimate fertilizer quantities.
5. Generate rainfall-related messages.

### Component 5: Data Layer

The current prototype uses CSV files:

- crop_requirements.csv
- soil_thresholds.csv
- fertilizer_content.csv

These contain the reference values used
by the calculation engine.

---

## 4. Recommendation Workflow

Step 1:
The user selects wheat or maize.

Step 2:
The user enters soil N, P, K and Mg values.

Step 3:
The user enters expected rainfall.

Step 4:
The frontend sends the input to Node.js.

Step 5:
Node.js forwards the request to FastAPI.

Step 6:
FastAPI loads the reference data.

Step 7:
The rule engine calculates nutrient information
and estimates fertilizer quantities.

Step 8:
FastAPI returns the results as JSON.

Step 9:
Node.js sends the results to AgriDash.

Step 10:
The frontend displays the calculations,
charts, and fertilizer cost estimates.

---

## 5. API Request Example

POST /recommend

```json
{
  "crop": "wheat",
  "soil_N": 50,
  "soil_P": 2.0,
  "soil_K": 5.0,
  "soil_Mg": 3.0,
  "rain_mm": 25
}
```

The response contains:

- soil_classes
- nutrient_deficit
- fertilizer_plan
- weather_message

---

## 6. Automated Testing

The project uses pytest to validate
its software components.

Testing areas include:

- Nutrient deficit calculations
- Fertilizer quantity calculations
- FastAPI endpoints
- Request validation

GitHub Actions runs tests automatically
when changes are pushed to the main branch.

---

## 7. Deployment Architecture

The Python FastAPI application is
containerized using Docker.

The Docker image contains:

- Python runtime
- Required dependencies
- FastAPI application
- Fertilizer calculation modules
- Reference datasets

The container is deployed to Render.

The Node.js backend communicates with
the deployed FastAPI service.

---

## 8. Important Scientific Limitations

This project is currently a prototype.

Software tests verify functionality but do not
establish the agronomic accuracy of fertilizer plans.

Important future validation requirements include:

- Consistent nutrient measurement units
- Appropriate conversion of soil test results
- Regional crop-specific fertilizer recommendations
- German fertilizer regulations
- Soil texture and fertility conditions
- Fertilizer nutrient composition
- Weather-dependent application timing

The system should not be used for actual
farm fertilization decisions without
agronomic validation.

---

## 9. Future Architecture Improvements

Planned extensions include:

- PostgreSQL database integration
- Farm and field management
- Soil report upload and extraction
- Weather API integration
- Machine learning models
- Historical recommendation tracking
- User authentication
- Multilingual interfaces
- More advanced fertilizer cost analytics

---

## 10. Developer

Anand Padmarajan

GitHub:
https://github.com/AnandPadmarajan
