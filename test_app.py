import pytest

from app import OrderProcessor


def test_successful_checkout():
    processor = OrderProcessor()
    order_payload = {
        "items": [
            {"product_id": "widget", "quantity": 2},
            {"product_id": "thingamajig", "quantity": 1},
        ]
    }

    result = processor.checkout(order_payload)

    assert result["subtotal"] == 65.75
    assert result["discount"] == 0.0
    assert result["total"] == 65.75


def test_invalid_discount():
    processor = OrderProcessor()
    order_payload = {
        "items": [{"product_id": "gadget", "quantity": 1}],
        "coupon_code": "WELCOME10",
    }

    # This test is intentionally written to expose the broken coupon schema.
    result = processor.checkout(order_payload)

    assert result["discount"] == 5.0
    assert result["total"] == 44.99


def test_out_of_stock():
    processor = OrderProcessor()
    order_payload = {
        "items": [{"product_id": "widget", "quantity": 999}],
    }

    with pytest.raises(ValueError, match="out of stock"):
        processor.checkout(order_payload)
