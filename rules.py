# القائمة المعتمدة للميزات الأساسية المتوقعة لكل مكان (FR-04)
EXPECTED_FEATURES = [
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

VALID_STATUSES = {"confirmed", "unavailable", "unverified", "missing"}


def is_place_suitable(user_needs, place_features):
    """
    Main Rule (امتداد منطقي لـ FR-01 و US-01):
    تتحقق مما إذا كانت جميع احتياجات المستخدم متوفرة ومؤكدة ('confirmed').
    ترجع True إذا كانت مناسبة، و False إذا لم تكن مناسبة.
    """
    # التعامل مع Invalid Inputs
    if not isinstance(user_needs, list) or not isinstance(place_features, dict):
        raise TypeError("user_needs must be a list and place_features must be a dict.")
    if len(user_needs) == 0:
        raise ValueError("user_needs cannot be empty.")

    for need in user_needs:
        if not isinstance(need, str):
            raise ValueError("Each item in user_needs must be a string.")
        
        status = place_features.get(need, "missing")
        if status not in VALID_STATUSES:
            raise ValueError(f"Invalid status '{status}' for feature '{need}'.")

        # إذا كان أي احتياج غير مؤكد (unavailable, unverified, missing) فالمكان غير مناسب
        if status != "confirmed":
            return False

    return True


def should_show_warning(place_features):
    """
    Special Rule (مبنية على FR-04):
    تتحقق مما إذا كانت هناك أي ميزة من EXPECTED_FEATURES ناقصة ('missing') أو غير موثقة ('unverified').
    ترجع True لإظهار تحذير، و False إذا كانت جميع المعلومات موثقة.
    """
    # التعامل مع Invalid Inputs
    if not isinstance(place_features, dict):
        raise TypeError("place_features must be a dict.")

    for feature in EXPECTED_FEATURES:
        # إذا لم تُذكر الميزة في بيانات المكان نعتبرها missing
        status = place_features.get(feature, "missing")
        if status not in VALID_STATUSES:
            raise ValueError(f"Invalid status '{status}' for feature '{feature}'.")

        # إذا كانت ناقصة أو غير موثقة يتم تفعيل التحذير
        if status in ("missing", "unverified"):
            return True

    return False
