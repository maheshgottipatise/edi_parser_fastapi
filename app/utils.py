
def detect_transaction_type(content: str) -> str:
    """
    Detect the EDI transaction type from the ST segment.
    Example: ST*850*0001
    """
    for line in content.split("~"):
        if line.startswith("ST*"):
            return line.split("*")[1]
    return "UNKNOWN"
