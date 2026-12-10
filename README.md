# Job Feed Backend

A Python Flask API for a fresher-focused job feed using the 325 fictional job posts supplied with the assignment.

### Features
- Fresher eligibility filtering.
- City normalization and duplicate removal.
- Search jobs by city and role.
- GET `/jobs?city=Pune&q=analyst` endpoint.
- Results returned as JSON, sorted by newest posting date.

### Run locally
```bash
pip install -r requirements.txt
python app.py
```

### Run tests
```bash
pytest -q
```
