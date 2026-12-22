from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT / "scripts" / "main.gd").read_text(encoding="utf-8")
SHOPPER = (ROOT / "scripts" / "shopper_npc.gd").read_text(encoding="utf-8")

class ShopCounterFlowTests(unittest.TestCase):
    def test_warehouse_goods_can_be_bulk_transferred_without_repurchase(self):
        self.assertIn("func _move_all_warehouse_stock_to_shop() -> void:", MAIN)
        self.assertIn("warehouse_stock[product_id] = 0", MAIN)
        self.assertIn("shop_inventory[product_id] = int(shop_inventory.get(product_id, 0)) + available", MAIN)
        self.assertIn("Fill shelves from GODOWN", MAIN)

    def test_shopper_waits_at_counter_until_player_or_staff_checks_out(self):
        self.assertIn("func wait_at_counter() -> void:", SHOPPER)
        self.assertIn("if waiting_for_checkout:", SHOPPER)
        self.assertIn("func _complete_counter_sale(shopper_node: Node3D) -> void:", MAIN)
        self.assertIn("_complete_counter_sale(counter_waiting_shoppers[0])", MAIN)

    def test_sale_cash_stays_at_counter_until_collected(self):
        self.assertIn("counter_cash += sale_price", MAIN)
        self.assertIn("func _collect_counter_cash() -> void:", MAIN)
        self.assertIn("balance += collected", MAIN)
        self.assertIn('counter_cash_label.text = "COUNTER CASH ₹%.0f" % counter_cash', MAIN)

    def test_shopper_carries_visible_product_and_leaves_after_checkout(self):
        self.assertIn("picked_item.visible = true", MAIN)
        self.assertIn("func complete_checkout() -> void:", SHOPPER)
        self.assertIn("func begin_leaving() -> void:", SHOPPER)

    def test_staff_auto_checkout_is_optional_and_requires_hired_clerk(self):
        self.assertIn("func _toggle_auto_counter_service() -> void:", MAIN)
        self.assertIn("not store_clerk_hired", MAIN)
        self.assertIn("_complete_counter_sale(counter_waiting_shoppers[0])", MAIN)

    def test_cashier_prompt_changes_based_on_waiting_customer(self):
        self.assertIn('interact_button.text = "SELL"', MAIN)
        self.assertIn('interact_button.text = "COLLECT"', MAIN)

if __name__ == "__main__":
    unittest.main()
