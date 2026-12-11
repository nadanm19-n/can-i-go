import pytest

from rules import EXPECTED_FEATURES, is_place_suitable, should_show_warning


# ==========================================================
# 1. الاختبارات الأساسية الأربعة (Boundary Tests)
# ==========================================================


def test_main_rule_at_boundary_all_needs_confirmed() -> None:
    """Test 1 - Main Rule (At Boundary: 100% of user needs confirmed) -> True."""
    user_needs = ["wheelchair_access", "quiet_zone", "accessible_bathroom"]
    place_features = {
        "wheelchair_access": "confirmed",
        "quiet_zone": "confirmed",
        "accessible_bathroom": "confirmed",
    }
    assert is_place_suitable(user_needs, place_features) is True


def test_main_rule_just_below_boundary_one_need_not_confirmed() -> None:
    """Test 2 - Main Rule (Just Below Boundary: N-1 confirmed, 1 unconfirmed) -> False."""
    user_needs = ["wheelchair_access", "quiet_zone", "accessible_bathroom"]
    place_features = {
        "wheelchair_access": "confirmed",
        "quiet_zone": "confirmed",
        "accessible_bathroom": "unverified",
    }
    assert is_place_suitable(user_needs, place_features) is False


def test_special_rule_just_below_boundary_zero_unverified_or_missing() -> None:
    """Test 3 - Special Rule (Just Below Boundary: 0 missing/unverified) -> False."""
    place_features = {feature: "confirmed" for feature in EXPECTED_FEATURES}
    place_features["elevator"] = "not_applicable"
    place_features["quiet_zone"] = "unavailable"
    assert should_show_warning(place_features) is False


def test_special_rule_at_boundary_one_unverified_feature() -> None:
    """Test 4 - Special Rule (At Boundary: 1 missing/unverified) -> True."""
    place_features = {feature: "confirmed" for feature in EXPECTED_FEATURES}
    place_features["lighting"] = "unverified"
    assert should_show_warning(place_features) is True


# ==========================================================
# 2. اختبار إضافي للمدخلات الخاطئة (Extra Invalid Inputs Test)
# ==========================================================


def test_extra_invalid_inputs() -> None:
    """Extra test verifying invalid inputs raise ValueError or TypeError."""
    with pytest.raises(ValueError):
        is_place_suitable([], {"wheelchair_access": "confirmed"})
    with pytest.raises(TypeError):
        should_show_warning(["not_a_dict"])  # type: ignore[arg-type]
