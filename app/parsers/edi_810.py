
from .base import parse_edi

def parse(content: str):
    segments = parse_edi(content)
    invoice = {}

    for seg in segments:
        if seg[0] == "BIG":
            invoice["invoice_number"] = seg[2]
            invoice["date"] = seg[1]
        elif seg[0] == "IT1":
            if "items" not in invoice:
                invoice["items"] = []
            invoice["items"].append({
                "line_number": seg[1],
                "quantity": seg[2],
                "price": seg[4],
                "product_id": seg[7]
            })
    return invoice
