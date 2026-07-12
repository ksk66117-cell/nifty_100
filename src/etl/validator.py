from pathlib import Path


def is_valid_ticker(ticker):
    if ticker is None:
        return False
    value = str(ticker).strip().upper()
    return bool(value and value.replace("-", "").replace("_", "").isalnum())


def is_valid_year(year):
    if year is None:
        return False
    value = str(year).strip()
    return value.isdigit() and len(value) == 4


def file_exists(path):
    return Path(path).exists()
