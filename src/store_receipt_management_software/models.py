"""Data models for store receipts."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Item:
    """A single item recorded on a receipt."""

    item_no: str
    name: str
    unit_price: float
    quantity: int

    def __post_init__(self) -> None:
        if not self.item_no.strip():
            raise ValueError("Item number cannot be empty.")
        if not self.name.strip():
            raise ValueError("Item name cannot be empty.")
        if self.unit_price < 0:
            raise ValueError("Unit price cannot be negative.")
        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

    @property
    def total_price(self) -> float:
        return self.unit_price * self.quantity


@dataclass
class Receipt:
    """A receipt containing the cashier, timestamp, and purchased items."""

    cashier_name: str
    date: str
    items: list[Item]

    def calculate_total(self) -> float:
        return sum(item.total_price for item in self.items)

    @classmethod
    def create(cls, cashier_name: str, items: list[Item]) -> Receipt:
        """Create a receipt using the current local date and time."""
        return cls(cashier_name, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), items)
