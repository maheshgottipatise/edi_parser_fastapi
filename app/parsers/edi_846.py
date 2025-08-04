
from .base import parse_edi

def parse(content: str):
    segments = parse_edi(content)
    inventory = []

    for seg in segments:
        if seg[0] == "LIN":
            item = {"product_id": seg[3]}
        elif seg[0] == "QTY":
            item["quantity"] = seg[2]
            inventory.append(item)
    return inventory
