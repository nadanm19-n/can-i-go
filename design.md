
# Can I Go? — UI/UX Design Documentation

**Role:** UI/UX Designer  
**Designer:** Rafeef  
**Branch:** `rafeef/design`  
**Design Tool:** Lovable

## 1. Design Overview

Can I Go? is an accessibility information application designed to help people with disabilities and caregivers make informed decisions before visiting places and events.

The design focuses on simplicity, clear navigation, readable information, and personalized accessibility results based on the user's selected needs.

## 2. Target Users

- People with physical disabilities.
- People with sensory accessibility needs.
- People with communication accessibility needs.
- Caregivers.

## 3. Main Screens

### 3.1 Home Screen

- **Purpose:** Introduce the application and explain its purpose.
- **Main Components:** Application logo, navigation bar, introductory section, Get Started button, and informational cards.
- **User Interactions:** Start the accessibility selection process or navigate to Browse and My needs.
- **Expected Result:** Users understand the application and how to begin using it.

### 3.2 My Accessibility Needs

- **Purpose:** Allow users to select their personal accessibility needs.
- **Main Components:** Nine selectable accessibility features grouped into three categories, selection counter, Clear all button, and Save & browse button.
- **User Interactions:** Select, deselect, and edit accessibility needs.
- **Expected Result:** Selected needs are used to personalize suitability results.

### 3.3 Places & Events

- **Purpose:** Allow users to browse and compare places and events.
- **Main Components:** Search bar, type filters, suitability filters, result counter, and listing cards.
- **User Interactions:** Search, filter results, edit needs, and open listing details.
- **Expected Result:** Users can explore places and events based on their accessibility preferences.

### 3.4 Place or Event Details

- **Purpose:** Present detailed accessibility information for a selected place or event.
- **Main Components:** Listing information, accessibility information, suitability result, warnings, and Edit my needs button.
- **User Interactions:** Review accessibility information and identify confirmed or unmet needs.
- **Expected Result:** Users receive relevant information to support their visiting decisions.

### 3.5 Accessibility Information

This section is included within the details screen.

- **Purpose:** Display the status of each accessibility feature.
- **Main Components:** Categorized features, status labels, status icons, and Your need indicators.
- **User Interactions:** Review individual accessibility features and their statuses.
- **Expected Result:** Users can distinguish confirmed, unavailable, and incomplete accessibility information.

### 3.6 Suitability Results and Warnings

These sections are displayed independently within the details screen.

- **Purpose:** Communicate personalized suitability results and incomplete information.
- **Main Components:** Suitable or Not Suitable label, confirmed needs counter, unmet needs explanation, and warning panel.
- **User Interactions:** Review results, identify unmet needs, and edit accessibility preferences.
- **Expected Result:** Users understand both suitability and information reliability before visiting.

## 4. Accessibility Features

The design includes the nine accessibility features specified in the approved project rules.

| Category | Feature | Identifier |
|---|---|---|
| Physical | Wheelchair Access | `wheelchair_access` |
| Physical | Elevator | `elevator` |
| Physical | Accessible Bathroom | `accessible_bathroom` |
| Physical | Accessible Seating | `accessible_seating` |
| Communication | Captions or Visual Information | `captions_or_visual_information` |
| Environmental | Noise Level | `noise_level` |
| Environmental | Crowd Level | `crowd_level` |
| Environmental | Lighting | `lighting` |
| Environmental | Quiet Zone | `quiet_zone` |

The prototype uses user-friendly labels such as Manageable noise level, Manageable crowd level, and Comfortable lighting.

## 5. Accessibility Information Statuses

| Status | UI Label | Meaning |
|---|---|---|
| `confirmed` | Confirmed | The feature is confirmed to be available. |
| `unavailable` | Unavailable | The feature is confirmed to be unavailable. |
| `unverified` | Unverified | The feature information has not been verified. |
| `missing` | Missing info | Information about the feature is missing. |
| `not_applicable` | Not applicable | The feature does not apply to the place or event. |

All five statuses are represented through readable text labels, distinguishable icons, and colors. The interface does not rely on color alone.

## 6. Business Rules Alignment

### 6.1 Main Rule — FR-01 / US-01

**Reference Function:** `is_place_suitable()`

- A place is suitable only when all selected accessibility needs are confirmed.
- If at least one selected need is not confirmed, the place is not considered suitable.
- The prototype displays the number of confirmed needs and identifies unmet needs.

### 6.2 Special Rule — FR-04

**Reference Function:** `should_show_warning()`

- A warning is displayed when at least one expected accessibility feature is missing or unverified.
- No active warning is required when there are zero missing or unverified expected features.
- Unavailable and not applicable statuses do not trigger this warning by themselves.

The prototype displays suitability results and information warnings independently.

The warning section identifies the affected features and advises users to contact the venue before visiting.

## 7. Design Boundary Scenarios

The following demonstration scenarios correspond to the approved boundary tests in `test_rules.py`.

| Scenario | Expected Result | Prototype Example |
|---|---|---|
| All 3 selected needs are confirmed | Suitable | Harbor Museum of Art |
| Only 2 out of 3 selected needs are confirmed | Not Suitable | Riverside Cinema |
| Zero missing or unverified features | No Warning | Riverside Cinema |
| One missing or unverified feature | Warning Displayed | Greenleaf Public Library |

Additional observed examples:

- Greenleaf Public Library displays Suitable with an independent warning for unverified lighting.
- Riverside Cinema displays Not Suitable without an active information warning.
- Spring Street Food Fair displays Not Suitable and a warning for missing accessible bathroom information.
- Changing accessibility preferences updates the displayed suitability result.

These examples demonstrate alignment with the approved business rules at the prototype interface level. They are not additional automated Python tests.

## 8. User Flow

1. Open the application.
2. Select accessibility needs.
3. Browse places or events.
4. Open a place or event details screen.
5. Review accessibility information.
6. Check the suitability result.
7. Review warnings about missing or unverified information.
8. Make an informed decision.

Users can return to the accessibility preferences screen and update their selected needs.

## 9. UI/UX Design Guidelines

The prototype follows these design principles:

- Clear and consistent navigation.
- Readable typography and descriptive headings.
- Consistent teal, mint, and light neutral colors.
- Rounded cards and consistent buttons.
- Clear accessibility status labels.
- Icons combined with text to communicate meaning.
- Visual identification of selected accessibility needs.
- Separate suitability and warning sections.
- Simple and understandable warning messages.
- Clear explanations of unmet accessibility needs.
- Consistent visual hierarchy and spacing.

The design aims to reduce confusion and make accessibility information easier to understand.

## 10. Prototype

**Tool:** Lovable

**Prototype Link:**  
https://can-i-go-accessibility-guide.lovable.app

**Prototype Scope:** Standalone interactive UI/UX demonstration.

The prototype contains demonstration places and events and illustrates the approved accessibility rules through its user interface.

The prototype is independent of the Python files in the GitHub repository. It is not connected to GitHub or integrated with `rules.py` or `test_rules.py`.

The design review covered the main screens, nine accessibility features, five information statuses, four boundary scenarios, and changes to suitability results after editing user preferences.

Internal implementation, mobile responsiveness, and full search and filter functionality have not been comprehensively verified.
