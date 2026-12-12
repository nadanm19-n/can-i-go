# القائمة المعتمدة للميزات الأساسية المتوقعة لكل مكان (FR-04)
EXPECTED_FEATURES: list[str] = [
    # Physical Accessibility
    "wheelchair_access",
    "elevator",
    "accessible_bathroom",
    "accessible_seating",
    # Communication Accessibility
    "captions_or_visual_information",
    # Environmental Accessibility
    "noise_level",
    "crowd_level",
    "lighting",
    "quiet_zone",
]

# الحالات المعتمدة بما فيها not_applicable للميزات التي لا تنطبق على طبيعة المكان
VALID_STATUSES: set[str] = {
    "confirmed",
    "unavailable",
    "unverified",
    "missing",
    "not_applicable",
}
        
def is_place_suitable(user_needs: list[str], place_features: dict[str, str]) -> bool:
    """
    Main Rule (امتداد منطقي لـ FR-01 و US-01):
    تتحقق مما إذا كانت جميع احتياجات المستخدم متوفرة ومؤكدة.
    """

    # 1. Validate input types
    if not isinstance(user_needs, list) or not isinstance(place_features, dict):
        raise TypeError("user_needs must be a list and place_features must be a dict.")

    if len(user_needs) == 0:
        raise ValueError("user_needs cannot be empty.")

 # 2. Validate ALL user needs and their statuses
    for need in user_needs:
        if not isinstance(need, str):
            raise ValueError("Each item in user_needs must be a string.")  # noqa: TRY004
        status = place_features.get(need, "missing")

        if status not in VALID_STATUSES:
            raise ValueError(f"Invalid status '{status}' for feature '{need}'.")

    # 3. Apply the Main Rule after validation
    for need in user_needs:
        if place_features.get(need, "missing") != "confirmed":
            return False

    return True
    
def should_show_warning(place_features: dict[str, str]) -> bool:
    """
    Special Rule (مبنية على FR-04):
    تعرض تحذيرًا إذا كانت أي ميزة مفقودة أو غير مؤكدة.
    """

    # 1. Validate input type
    if not isinstance(place_features, dict):
        raise TypeError("place_features must be a dict.")

    # 2. Validate ALL expected feature statuses
    for feature in EXPECTED_FEATURES:
        status = place_features.get(feature, "missing")

        if status not in VALID_STATUSES:
            raise ValueError(f"Invalid status '{status}' for feature '{feature}'.")

    # 3. Apply the Special Rule after validation
    for feature in EXPECTED_FEATURES:
        status = place_features.get(feature, "missing")

        if status in ("missing", "unverified"):
            return True

    return False
