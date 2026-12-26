# Local Log Analyzer

A lightweight Python CLI that counts INFO, WARNING and ERROR entries and generates a JSON summary.

## Requirements
- Python 3
- No external packages

## Run
python3 analyzer.py --log sample_logs/app_sample.log --out reports/summary.json

## Tests
python3 -m unittest discover -s tests -v

## Limitations
- Expects the log level as the third whitespace-separated field.
- Counts only INFO, WARNING and ERROR.
- Sample logs are synthetic.
