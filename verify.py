"""Check cached Excel results by discounting each cash flow separately. Python 3, standard library."""
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from math import isclose
from pathlib import Path

with ZipFile(Path(__file__).with_name("TES-Valuation.xlsx")) as book:
    root = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
values = {c.get("r"): c.findtext("{*}v") for c in root.findall(".//{*}c")}
def check(cell, expected):
    assert isclose(float(values[cell]), expected, abs_tol=1e-9), cell

for i, (years, rate) in enumerate([(4, .11304), (8, .12494), (15, .13120)], 7):
    def price(bp):
        factor = 1 + rate + bp / 10000
        return sum(100 * rate / factor**t for t in range(1, years+1)) + 100 / factor**years
    for col, bp in zip("EFG", [0, -100, 100]):
        check(f"{col}{i}", price(bp))
    for col, bp in zip("HI", [-100, 100]):
        check(f"{col}{i}", price(bp)/100 - 1)
    for col, bp in zip("BCDEFGHI", [-200, -150, -100, -50, 50, 100, 150, 200]):
        check(f"{col}{i+6}", price(bp)/100 - 1)
print("All 39 original scenario outputs verified.")
