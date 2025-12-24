from typing import List, Dict

def load_icd_txt(path: str) -> List[Dict]:
    records = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # split on first whitespace
            parts = line.split(maxsplit=1)
            if len(parts) != 2:
                continue

            code, description = parts
            records.append({
                "code": code,
                "description": description,
                "text": f"{code} - {description}"
            })

    return records
