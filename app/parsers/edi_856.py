
from .base import parse_edi

def parse(content: str):
    segments = parse_edi(content)
    shipment = {}

    for seg in segments:
        if seg[0] == "BSN":
            shipment["shipment_id"] = seg[2]
            shipment["date"] = seg[3]
        elif seg[0] == "HL" and seg[3] == "P":
            shipment["shipments"] = []
        elif seg[0] == "MAN":
            shipment["tracking_number"] = seg[2]
    return shipment
