"""Signed departure from each reported benchmark, in millimetres."""
import csv
from decimal import Decimal


def delta(row):
    scale = {'cm': 10, 'mm': 1}[row['unit']]
    return (Decimal(row['reported']) - Decimal(row['reference'])) * scale


if __name__ == '__main__':
    with open('examples/measurements.csv') as stream:
        for row in csv.DictReader(stream):
            print(row['quantity'], f'{delta(row):+.2f} mm')
