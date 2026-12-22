from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT / "scripts" / "main.gd").read_text(encoding="utf-8")
NPC_MANAGER = (ROOT / "scripts" / "npc_manager.gd").read_text(encoding="utf-8")
SHOPPER = (ROOT / "scripts" / "shopper_npc.gd").read_text(encoding="utf-8")
TRAFFIC = (ROOT / "scripts" / "traffic_system.gd").read_text(encoding="utf-8")


class CrowdCameraTrafficUpgradeTests(unittest.TestCase):
    def test_camera_orbit_has_full_vertical_range_independent_of_zoom(self):
        self.assertIn("cam_pitch = clampf(cam_pitch + delta.y, 0.10, 1.45)", MAIN)
        self.assertIn("func _zoom_camera(delta_val: float) -> void:", MAIN)
        self.assertIn("cam_distance = clampf(cam_distance + delta_val, 4.5, 64.0)", MAIN)

    def test_camera_can_be_dragged_with_touch_and_mouse(self):
        self.assertIn("func _input(event: InputEvent) -> void:", MAIN)
        self.assertIn("event is InputEventScreenTouch", MAIN)
        self.assertIn("event is InputEventScreenDrag", MAIN)
        self.assertIn("event is InputEventMouseMotion", MAIN)
        self.assertIn("MOUSE_BUTTON_RIGHT", MAIN)
        self.assertIn("MOUSE_BUTTON_MIDDLE", MAIN)
        self.assertIn("look_pad.mouse_filter = Control.MOUSE_FILTER_IGNORE", MAIN)

    def test_idle_forecourt_queue_vehicles_are_removed(self):
        self.assertIn("const WAITING_CAR_LIMIT: int = 0", MAIN)
        self.assertIn('car = _make_car(Vector3(-38.0, 0.0, TrafficSystem.HIGHWAY_Z_EASTBOUND), "CustomerCar", CustomerCar.VehicleState.ARRIVING)', MAIN)
        self.assertIn("Vector3(68.0, 0.0, HIGHWAY_Z_EASTBOUND)", TRAFFIC)

    def test_ambient_crowd_is_larger_and_quality_scaled(self):
        self.assertIn("max_ambient_npcs = 3", NPC_MANAGER)
        self.assertIn("max_ambient_npcs = 6", NPC_MANAGER)
        self.assertIn("max_ambient_npcs = 8", NPC_MANAGER)
        self.assertIn("Vector3(-21.0 + float(idx) * 5.5, 0.0, 8.8)", MAIN)

    def test_ambient_npcs_get_reassigned_when_they_stay_stuck(self):
        self.assertIn("npc.stuck_timer > 3.0", NPC_MANAGER)
        self.assertIn("_assign_next_ambient_goal(npc)", NPC_MANAGER)

    def test_more_shoppers_visit_and_complete_checkout_automatically(self):
        self.assertIn("grocery_shopper_timer >= 5.5", MAIN)
        self.assertIn("grocery_shoppers.size() < max_grocery_shoppers", MAIN)
        self.assertIn("checkout_reached.emit(self)", SHOPPER)

    def test_shopper_retries_or_recovers_when_route_is_blocked(self):
        self.assertIn("if _stuck_timer > 2.2:", SHOPPER)
        self.assertIn("_active_route = navigation_manager.find_route(global_position, target)", SHOPPER)
        self.assertIn("global_position += sidestep", SHOPPER)


if __name__ == "__main__":
    unittest.main()
