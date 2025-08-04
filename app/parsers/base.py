
def parse_segment(segment: str) -> list:
    return segment.strip().split("*")

def parse_edi(content: str) -> list:
    return [parse_segment(seg) for seg in content.strip().split("~") if seg]
