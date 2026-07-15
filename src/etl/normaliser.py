def normalize_year(year):
    """
    Convert year to integer.
    """
    try:
        return int(year)
    except:
        return None


def normalize_ticker(ticker):
    """
    Convert ticker to uppercase and remove extra spaces.
    """
    if ticker is None:
        return ""

    return str(ticker).strip().upper()