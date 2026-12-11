"""Recover season.json from a published site page: python3 extract_data.py page.html season.json"""
import sys, re
h = open(sys.argv[1]).read()
m = re.search(r'<script id="data" type="application/json">(.*?)</script>', h, re.S)
open(sys.argv[2], "w").write(m.group(1).replace("<\\/", "</"))
print("recovered", sys.argv[2])
