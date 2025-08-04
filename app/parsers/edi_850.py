
from .base import parse_edi

def parse(content: str):
    segments = parse_edi(content)
    purchase_orders = []
    current_po = {}

    for seg in segments:
        if seg[0] == "BEG":
            current_po["po_number"] = seg[3]
            current_po["date"] = seg[5]
        elif seg[0] == "N1":
            if seg[1] == "ST":
                current_po["ship_to"] = seg[2]
        elif seg[0] == "PO1":
            if "items" not in current_po:
                current_po["items"] = []
            current_po["items"].append({
                "line_number": seg[1],
                "quantity": seg[2],
                "unit_price": seg[4],
                "product_id": seg[7]
            })
    purchase_orders.append(current_po)
    return purchase_orders
