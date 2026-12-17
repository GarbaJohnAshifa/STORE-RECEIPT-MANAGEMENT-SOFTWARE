"""Tests for receipt and item business models."""

from store_receipt_management_software.models import Item, Receipt


def test_item_total_price_is_unit_price_times_quantity() -> None:
    item = Item(item_no="A1", name="Tea", unit_price=2.5, quantity=4)

    assert item.total_price == 10.0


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
