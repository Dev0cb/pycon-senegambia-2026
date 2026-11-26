import sys
import os
from dataclasses import dataclass

@dataclass
class OrderLine:
    label: str
    unit_price: float
    quantity: int

def receipt(line, rate):
    total = line.unit_price * line.quantity * (1 - rate)
    return "Commande {}: {} unité(s), total {:.2f} EUR".format(line.label, line.quantity, total)

sys.stdout.write(receipt(OrderLine("T-shirt", 20.0, 2), "0.1"))
