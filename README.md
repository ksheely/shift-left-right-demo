# Shift-Left vs Shift-Right Demo

## Shift-Left
- Run tests early with pytest
- CI pipeline runs tests automatically

## Shift-Right
- Simulate runtime behavior
- Log real errors

## Run Locally

Install dependencies:
pip install -r requirements.txt

Run tests:
pytest -v

Simulate production:
python monitoring/monitor.py
