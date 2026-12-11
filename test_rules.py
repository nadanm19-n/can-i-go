import unittest
from rules import is_place_suitable, should_show_warning, EXPECTED_FEATURES


class TestAccessibilityRules(unittest.TestCase):

    # ==========================================
    # 1. اختبارات القاعدة الأساسية (Main Rule)
    # ==========================================

    def test_main_rule_all_needs_confirmed(self):
        """اختبار 1 (Main Rule): جميع احتياجات المستخدم مؤكدة -> True"""
        user_needs = ["wheelchair_access", "quiet_zone"]
        place_features = {
            "wheelchair_access": "confirmed",
            "quiet_zone": "confirmed",
            "elevator": "unavailable"
        }
        self.assertTrue(is_place_suitable(user_needs, place_features))

    def test_main_rule_one_need_not_confirmed(self):
        """اختبار 2 (Main Rule): أحد الاحتياجات غير متوفر أو غير مؤكد -> False"""
        user_needs = ["wheelchair_access", "accessible_bathroom"]
        place_features = {
            "wheelchair_access": "confirmed",
            "accessible_bathroom": "unavailable"
        }
        self.assertFalse(is_place_suitable(user_needs, place_features))

    # ==========================================
    # 2. اختبارات القاعدة الخاصة (Special Rule - FR-04)
    # ==========================================

    def test_special_rule_missing_or_unverified_triggers_warning(self):
        """اختبار 3 (Special Rule): وجود ميزة متوقعة ناقصة أو غير موثقة -> True (تحذير)"""
        place_features = {feature: "confirmed" for feature in EXPECTED_FEATURES}
        # نجعل واحدة من الميزات غير موثقة
        place_features["lighting"] = "unverified"
        self.assertTrue(should_show_warning(place_features))

    def test_special_rule_all_expected_verified_no_warning(self):
        """اختبار 4 (Special Rule): جميع الميزات المتوقعة موثقة (حتى لو unavailable) -> False (بدون تحذير)"""
        place_features = {feature: "confirmed" for feature in EXPECTED_FEATURES}
        # unavailable تعتبر معلومة موثقة ومؤكدة، لذا لا تسبب تحذيرًا
        place_features["elevator"] = "unavailable"
        self.assertFalse(should_show_warning(place_features))

    # ==========================================
    # 3. اختبار إضافي للمدخلات الخاطئة (Invalid Inputs)
    # ==========================================

    def test_invalid_inputs_raise_errors(self):
        """التحقق من رفض المدخلات الخاطئة أو الفارغة كما هو محدد في الـ Contract"""
        with self.assertRaises(ValueError):
            is_place_suitable([], {"wheelchair_access": "confirmed"})
        with self.assertRaises(TypeError):
            should_show_warning(["not_a_dict"])


if __name__ == "__main__":
    unittest.main()
