# loaders/icd_order_parser.py
import re
from typing import List

def parse_icd_order_file(path: str) -> List[dict]:
    records = []

    with open(path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue

            m = re.match(r'^(\d{5})\s+([A-Z]\d{2,4})\s+(\d+)\s+(.+)$', line)
            if not m:
                continue

            order_no, code, level, desc = m.groups()

            # parent logic (IMPORTANT)
            parent = None
            if "." in code:
                parent = code.rsplit(".", 1)[0]
            elif len(code) > 3:
                parent = code[:3]

            metadata = {
                "code": code,
                "description": desc,
                "level": int(level),
                "parent": parent,
                "chapter": code[0],
                "line_number": line_num,
                "order": int(order_no),
            }

            records.append({
                    "code":code,
                    "text":f"{code} - {desc}",
                    "metadata":metadata
            })

            # records.append(
            #     ICDRecord(
            #         code=code,
            #         text=f"{code} - {desc}",
            #         metadata=metadata
            #     )
            # )

    return records
