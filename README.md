# Beep Job Feed API

A lightweight Python REST API for discovering fresher-friendly job opportunities, developed for the Beep Engineering hiring task.

## Features

- Case-insensitive city normalization and alias handling.
- Minimum experience extraction and fresher eligibility filtering.
- Case-insensitive duplicate removal.
- Partial job title search.
- Combined city and role filters.
- Newest-first sorting.
- JSON REST API with query parameter validation.

## Tech Stack

- Python
- Flask
- Pytest
- Gunicorn
- JSON dataset containing 325 fictional job posts.

## Local Setup

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```


## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API information |
| GET | /jobs | All fresher-eligible jobs |
| GET | /jobs?city=Pune | Filter by city |
| GET | /jobs?q=analyst | Search by job title |
| GET | /jobs?city=Pune&q=analyst | Combined filters |
| GET | /jobs?fresher_only=false | Include all experience levels |

## Query Parameters

| Parameter | Required | Default | Description |
|---|---|---|---|
| city | No | None | Case-insensitive city filter |
| q | No | None | Partial job title match |
| fresher_only | No | true | Restrict results to fresher-eligible jobs |

Invalid values for fresher_only return HTTP 400. Searches without matching jobs return an empty JSON array.

## Testing

```bash
python -m pytest -q
```

Test results:

- Original tests: 3 passed
- Search tests: 13 passed
- API tests: 9 passed
- Total: 25 passed

The original test cases have been preserved without modification.

## Implementation Decisions

The application uses the existing JSON dataset instead of introducing a database. Business logic remains separate from the Flask API layer, making the search functionality reusable and independently testable.

## Limitations

- Uses a static fictional job dataset.
- No authentication, pagination or database integration.
- Hidden evaluation tests have not been verified.

## Live Deployment

- **Live API:** https://beep-job-feed-api-ptsl.onrender.com/
- **Example Search:** https://beep-job-feed-api-ptsl.onrender.com/jobs?city=Pune&q=analyst
- **Hosting:** Render
- **Production Server:** Gunicorn

The service may take some time to respond after inactivity if hosted on Render's free tier.

## AI Assistance

ChatGPT was used to assist with debugging, API implementation, test design and documentation.
