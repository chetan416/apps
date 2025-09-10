# import necessary libraries
import csv
import re
from collections import defaultdict,Counter

with open ('sample.csv', newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    print("Headers:", reader.fieldnames)

def parse_amount(raw):
    s = str(raw).strip()
    s = s.replace(',','')
    s_clean = re.sub(r'[^\d.]','',s)
    return float(s_clean) if s_clean else 0.0

def find_column(headers,keywords):
    low = [h.lower() for h in headers]
    for k in keywords:
        for i,h in enumerate(low):
            if k in h:
                return headers[i]
    return None

def auto_categorize(description):
    kw_map = {
        "Salary" : ["salary", "credit", "income","payroll"],
        "Grocery" : ["grocery", "supermarket", "bigbasket", "walmart", "costco"],
        "Transport" : ["uber", "lyft", "taxi", "bus", "metro", "train", "flight"]
    }

    if not description:
        return "Uncategorized"
    d = description.lower()
    for cat, kws in kw_map.items():
        for kw in kws:
            if kw in d:
                return cat
    return "Uncategorized"
