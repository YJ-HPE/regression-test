class OrderProcessor:
    """Simple e-commerce order service for checkout and validation."""

    def __init__(self):
        self.inventory = {
            "widget": {"price": 25.00, "stock": 10},
            "gadget": {"price": 49.99, "stock": 5},
            "thingamajig": {"price": 15.75, "stock": 20},
        }

        # Developer-introduced schema change: promo_value instead of discount_pct
        self.coupon_db = {
            "WELCOME10": {"promo_value": 0.10},
            "VIP20": {"promo_value": 0.20},
        }

    def checkout(self, order_payload: dict) -> dict:
        """Calculate order totals, apply coupon discounts, and verify stock."""
        if "items" not in order_payload or not isinstance(order_payload["items"], list):
            raise ValueError("Order payload must include an items list.")

        subtotal = 0.0
        for item in order_payload["items"]:
            product_id = item.get("product_id")
            quantity = item.get("quantity", 0)
            if product_id not in self.inventory:
                raise ValueError(f"Unknown product_id: {product_id}")

            stock_item = self.inventory[product_id]
            if quantity > stock_item["stock"]:
                raise ValueError(f"Product {product_id} is out of stock.")

            line_total = stock_item["price"] * quantity
            subtotal += line_total

        discount_amount = 0.0
        coupon_code = order_payload.get("coupon_code")
        if coupon_code:
            coupon = self.coupon_db.get(coupon_code)
            if coupon is None:
                raise ValueError("Invalid coupon code.")

            # Support both new (`discount_pct`) and legacy (`promo_value`) keys
            discount_pct = coupon.get("discount_pct", coupon.get("promo_value"))
            if discount_pct is None:
                raise ValueError("Coupon data missing discount percentage.")
            try:
                discount_pct = float(discount_pct)
            except (TypeError, ValueError):
                raise ValueError("Coupon discount value is not a number.")

            discount_amount = subtotal * discount_pct


        total = subtotal - discount_amount
        return {
            "subtotal": round(subtotal, 2),
            "discount": round(discount_amount, 2),
            "total": round(total, 2),
        }
