import unittest
from rules import is_place_suitable, should_show_warning, EXPECTED_FEATURES


class TestAccessibilityRules(unittest.TestCase):

    # ==========================================================
    # 1. الاختبارات الأساسية الأربعة (Boundary Tests)
    # ==========================================================

    def test_main_rule_at_boundary_all_needs_confirmed(self):
        """
        Test 1 - Main Rule (At Boundary: 100% of user needs confirmed):
        جميع احتياجات المستخدم مؤكدة -> يرجع True.
        """
        user_needs = ["wheelchair_access", "quiet_zone", "accessible_bathroom"]
        place_features = {
            "wheelchair_access": "confirmed",
            "quiet_zone": "confirmed",
            "accessible_bathroom": "confirmed",
        }
        self.assertTrue(is_place_suitable(user_needs, place_features))

    def test_main_rule_just_below_boundary_one_need_not_confirmed(self):
        """
        Test 2 - Main Rule (Just Below Boundary: N-1 needs confirmed, 1 unconfirmed):
        جميع الاحتياجات مؤكدة ما عدا احتياج واحد فقط غير مؤكد -> يرجع False.
        """
        user_needs = ["wheelchair_access", "quiet_zone", "accessible_bathroom"]
        place_features = {
            "wheelchair_access": "confirmed",
            "quiet_zone": "confirmed",
            "accessible_bathroom": "unverified",
        }
        self.assertFalse(is_place_suitable(user_needs, place_features))

    def test_special_rule_just_below_boundary_zero_unverified_or_missing(self):
        """
        Test 3 - Special Rule (Just Below Boundary: 0 missing/unverified features):
        التحذير يبدأ عند 1، لذا 0 ميزات ناقصة/غير موثقة هي القيمة التي قبل الحد مباشرة -> يرجع False (بدون تحذير).
        """
        place_features = {feature: "confirmed" for feature in EXPECTED_FEATURES}
        place_features["elevator"] = "not_applicable"
        place_features["quiet_zone"] = "unavailable"
        self.assertFalse(should_show_warning(place_features))

    def test_special_rule_at_boundary_one_unverified_feature(self):
        """
        Test 4 - Special Rule (At Boundary: 1 missing/unverified feature):
        بما أن التحذير يبدأ عند وجود ميزة واحدة ناقصة أو غير موثقة (الحد = 1) -> يرجع True (تفعيل التحذير).
        """
        place_features = {feature: "confirmed" for feature in EXPECTED_FEATURES}
        place_features["lighting"] = "unverified"
        self.assertTrue(should_show_warning(place_features))

    # ==========================================================
    # 2. اختبار إضافي للمدخلات الخاطئة (Extra Invalid Inputs Test)
    # ==========================================================

    def test_extra_invalid_inputs(self):
        """اختبار إضافي للتحقق من رفض المدخلات الخاطئة كما في الـ Contract"""
        with self.assertRaises(ValueError):
            is_place_suitable([], {"wheelchair_access": "confirmed"})
        with self.assertRaises(TypeError):
            should_show_warning(["not_a_dict"])


if __name__ == "__main__":
    unittest.main()
