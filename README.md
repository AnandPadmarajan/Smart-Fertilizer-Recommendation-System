# Smart Fertilizer Recommendation System 🌱

[![Python Tests](https://github.com/AnandPadmarajan/Smart-Fertilizer-Recommendation-System/actions/workflows/python-tests.yml/badge.svg)](https://github.com/AnandPadmarajan/Smart-Fertilizer-Recommendation-System/actions/workflows/python-tests.yml)

**AgriDash backend | Python · FastAPI · Pandas · Docker**

An educational decision-support prototype for exploring soil nutrient classifications and fertilizer calculation logic for **wheat and maize**, initially focused on **Germany**.

> **Important:** This project is a prototype, not field-ready agronomic advice. Soil-test concentrations and crop nutrient requirements may use different units or analytical methods. The calculations and weather adjustments must be validated against locally applicable German fertilizer rules and expert recommendations before agricultural use.

## Features

- Request soil N, P, K and Mg measurements, crop, and rainfall information through a REST API.
- Classify P, K and Mg using configurable soil-class tables.
- Calculate illustrative nutrient deficits and fertilizer quantities using a rule-based pipeline.
- Combine DAP, urea and MOP in an illustrative fertilizer plan.
- Return a rainfall-related warning and health-check response.
- Run locally or in Docker; FastAPI service can be hosted on Render.

## Project structure

```text
Smart-Fertilizer-Recommendation-System/
├── api/                 # FastAPI application (app.py)
├── engine/              # CSV loader, calculator, optimizer, weather logic
├── data/                # Input CSV datasets
├── files/               # Additional project files
├── main.py              # Local engine entry point
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore
```

## Quick start

Requirements: Python and pip. Run the following from the repository root.

```bash
git clone https://github.com/AnandPadmarajan/Smart-Fertilizer-Recommendation-System.git
cd Smart-Fertilizer-Recommendation-System
python -m venv .venv
```

Activate your virtual environment:

- **Windows CMD:** `.venv\Scripts\activate.bat`
- **Windows PowerShell:** `.venv\Scripts\Activate.ps1`
- **macOS/Linux:** `source .venv/bin/activate`

Install dependencies and run the API:

```bash
python -m pip install -r requirements.txt
python -m uvicorn api.app:app --reload
```

Interactive API documentation: **http://127.0.0.1:8000/docs**

## API endpoints

### `GET /health`

Expected response when the deployed application includes the health route:

```json
{"status": "ok"}
```

### `POST /recommend`

Example request using the current prototype input schema:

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

The endpoint returns fields such as `soil_classes`, `nutrient_deficit`, `fertilizer_plan`, and `weather_message`. The numeric output is **for demonstration and validation**, not a validated recommendation. See `/docs` for the schema running in your deployment.

## Docker

From the repository root:

```bash
docker build -t fertilizer-api .
docker run --rm -p 8000:8000 fertilizer-api
```

Then open **http://localhost:8000/docs**.

## Deployment

FastAPI documentation URL (when service is available):

https://smart-fertilizer-recommendation-system.onrender.com/docs

The separately developed **AgriDash** frontend can call the Node.js backend, which forwards requests to this FastAPI service. Configure the actual deployed endpoint in your frontend/backend settings rather than assuming localhost works in production.

## Data and scientific limitations

- Crop nutrient requirements must be matched to yield target, region, soil type, and applicable rules.
- Soil-test P/K/Mg classes depend on extraction method and units; soil-test values should **not** be directly subtracted from crop requirements without an appropriate calibrated method.
- Fertilizer labels often express phosphate as **P₂O₅** and potash as **K₂O**, not elemental P/K. Preserve these distinctions.
- A high-rainfall alert should not automatically be interpreted as permission to reduce the overall crop N need; application timing and nutrient planning require agronomic review.
- Dataset values and local legal requirements should be validated before any real-world use.

## Roadmap

- [ ] Validate source tables, provenance, units and conversions.
- [ ] Add request validation and automated tests.
- [ ] Replace the prototype rainfall adjustment with evidence-based risk messaging.
- [ ] Document configuration and connect the AgriDash UI.
- [ ] Add transparent assumptions and downloadable reports.
- [ ] Evaluate ML only after obtaining reliable field observations and expert-validated labels.

## 🧪 Automated Testing

This project uses pytest and GitHub Actions
for automated software testing.

### Run Tests Locally

```bash
python -m pip install pytest httpx
python -m pytest tests/ -v
```

### Testing Components

- Nutrient deficit calculations
- Fertilizer optimization logic
- FastAPI health endpoint
- Fertilizer recommendation endpoint
- API request validation

### Continuous Integration

GitHub Actions automatically runs the testing
suite when changes are pushed to the main branch.

**Note:** Passing software tests does not establish
agronomic accuracy. Fertilizer recommendations
require further scientific and regulatory validation.

## 📚 Architecture Documentation

For a detailed explanation of the system components,
API communication, recommendation workflow, and
deployment architecture, see:

docs/architecture.md

## Author

**Anand Padmarajan** · [GitHub](https://github.com/AnandPadmarajan)
