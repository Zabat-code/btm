import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).parents[2] / "game" / "python-packages"))
from btm_combat_pictorico import (element_color, event_alpha, rgba, state_color)


class CombatPictoricoTest(unittest.TestCase):
    def test_element_colors_are_distinct(self):
        self.assertNotEqual(element_color("fuego"), element_color("agua"))
        self.assertNotEqual(element_color("luz"), element_color("sombra"))

    def test_real_negative_state_wins_over_buff(self):
        self.assertEqual(state_color({"bendicion": 2, "veneno": 1}), "#719d6e")

    def test_unknown_or_empty_state_has_no_tint(self):
        self.assertIsNone(state_color({"inventado": 2}))
        self.assertIsNone(state_color({}))

    def test_reduced_animation_suppresses_flash(self):
        self.assertEqual(event_alpha(.1, reduced=True), 0)
        self.assertGreater(event_alpha(.1), 0)
        self.assertEqual(event_alpha(1.0), 0)

    def test_rgba_is_bounded(self):
        self.assertEqual(rgba("#abcdef", 999), "#abcdefff")
        self.assertEqual(rgba("#abcdef", -2), "#abcdef00")


if __name__ == "__main__":
    unittest.main(verbosity=2)
