from typing import Any

import pytest

from rules import EXPECTED_FEATURES, is_place_suitable, should_show_warning

# ==========================================================
# 1. الاختبارات الأساسية الأربعة (Boundary Tests)
# ==========================================================


def test_main_rule_at_boundary_all_needs_confirmed() -> None:
    """Test 1 - Main Rule (At Boundary: 100% of user needs confirmed) -> True."""
    # Arrange
    user_needs = ["wheelchair_access", "quiet_zone", "accessible_bathroom"]
    place_features = {
        "wheelchair_access": "confirmed",
        "quiet_zone": "confirmed",
        "accessible_bathroom": "confirmed",
    }

    # Act
    result = is_place_suitable(user_needs, place_features)

    # Assert
    assert result is True


def test_main_rule_just_below_boundary_one_need_not_confirmed() -> None:
    """Test 2 - Main Rule (Just Below Boundary: N-1 confirmed, 1 unconfirmed) -> False."""
    # Arrange
    user_needs = ["wheelchair_access", "quiet_zone", "accessible_bathroom"]
    place_features = {
        "wheelchair_access": "confirmed",
        "quiet_zone": "confirmed",
        "accessible_bathroom": "unverified",
    }

    # Act
    result = is_place_suitable(user_needs, place_features)

    # Assert
    assert result is False


def test_special_rule_just_below_boundary_zero_unverified_or_missing() -> None:
    """Test 3 - Special Rule (Just Below Boundary: 0 missing/unverified) -> False."""
    # Arrange
    place_features = {feature: "confirmed" for feature in EXPECTED_FEATURES}
    place_features["elevator"] = "not_applicable"
    place_features["quiet_zone"] = "unavailable"

    # Act
    result = should_show_warning(place_features)

    # Assert
    assert result is False


def test_special_rule_at_boundary_one_unverified_feature() -> None:
    """Test 4 - Special Rule (At Boundary: 1 missing/unverified) -> True."""
    # Arrange
    place_features = {feature: "confirmed" for feature in EXPECTED_FEATURES}
    place_features["lighting"] = "unverified"

    # Act
    result = should_show_warning(place_features)

    # Assert
    assert result is True


# ==========================================================
# 2. اختبارات إضافية للمدخلات الخاطئة (Extra Invalid Inputs Tests)
# ==========================================================


def test_extra_invalid_input_empty_user_needs() -> None:
    """Extra Test 1 - Empty user_needs list raises ValueError."""
    # Arrange
    user_needs: list[str] = []
    place_features = {"wheelchair_access": "confirmed"}

    # Act & Assert
    with pytest.raises(ValueError):
        is_place_suitable(user_needs, place_features)


def test_extra_invalid_input_non_dict_place_features() -> None:
    """Extra Test 2 - Non-dict place_features raises TypeError."""
    # Arrange
    invalid_place_features: Any = ["not_a_dict"]

    # Act & Assert
    with pytest.raises(TypeError):
        should_show_warning(invalid_place_features)
