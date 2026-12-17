"""Unit tests for receipt and item business logic."""

import pytest

from store_receipt_management_software.models import Item, Receipt


def test_item_total_price_is_unit_price_times_quantity() -> None:
    item = Item(item_no="A1", name="Tea", unit_price=2.5, quantity=4)

    assert item.total_price == 10.0


def test_item_initialization_preserves_fields() -> None:
    item = Item(item_no="A1", name="Tea", unit_price=2.5, quantity=4)

    assert item.item_no == "A1"
    assert item.name == "Tea"
    assert item.unit_price == 2.5
    assert item.quantity == 4


def test_receipt_initialization_preserves_fields() -> None:
    items = [Item(item_no="A1", name="Tea", unit_price=2.5, quantity=4)]
    receipt = Receipt(cashier_name="Alex", date="2026-12-17 10:00:00", items=items)

    assert receipt.cashier_name == "Alex"
    assert receipt.date == "2026-12-17 10:00:00"
    assert receipt.items == items


def test_receipt_calculates_total_for_all_items() -> None:
    receipt = Receipt(
        cashier_name="Alex",
        date="2026-12-17 10:00:00",
        items=[
            Item(item_no="A1", name="Tea", unit_price=2.5, quantity=4),
            Item(item_no="B2", name="Bread", unit_price=1.5, quantity=2),
        ],
    )

    assert receipt.calculate_total() == 13.0


def test_empty_receipt_total_is_zero() -> None:
    receipt = Receipt(cashier_name="Alex", date="2026-12-17 10:00:00", items=[])

    assert receipt.calculate_total() == 0


@pytest.mark.parametrize(
    ("item_no", "name", "unit_price", "quantity"),
    [
        ("", "Tea", 2.5, 1),
        ("A1", "  ", 2.5, 1),
        ("A1", "Tea", -0.01, 1),
        ("A1", "Tea", 2.5, 0),
        ("A1", "Tea", 2.5, -1),
    ],
)
def test_item_rejects_invalid_values(
    item_no: str, name: str, unit_price: float, quantity: int
) -> None:
    with pytest.raises(ValueError):
        Item(item_no=item_no, name=name, unit_price=unit_price, quantity=quantity)
