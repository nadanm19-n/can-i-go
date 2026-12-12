# Can I Go? — User Research Documentation

**Role:** User Researcher  
**Researcher:** Taliya Alamoudi  
**Branch:** `taliya/research`

## 1. Research Overview

### Purpose of the Research

The purpose of this research is to understand the accessibility challenges people with disabilities and their caregivers experience when planning visits to public places and events.

The research explores how physical accessibility, communication support, environmental conditions, and information reliability influence visiting decisions.

The findings guide the requirements and UI/UX design of Can I Go?, a proposed accessibility information solution that supports informed visiting decisions.

### Research Question

What information do people with disabilities and their caregivers need before deciding whether to visit a place or event?

### Target Participants

- People with physical disabilities.
- People with sensory accessibility needs.
- People with communication accessibility needs.
- People with cognitive accessibility needs.
- People with multiple accessibility needs.
- Caregivers of people with disabilities.

---

## 2. Research Methodology

The research combines quantitative and qualitative methods to understand accessibility challenges, user needs, and visiting behaviors.

### 2.1 Quantitative Research

- **Method:** Google Forms survey.
- **Total collected responses:** 35.
- **Eligible responses:** 34.
- **Purpose:** Identify accessibility challenges, information gaps, user preferences, and visiting behaviors.

### 2.2 Qualitative Research

- **Method:** Semi-structured interviews.
- **Number of participants:** 10.
- **Questions per participant:** 4.
- **Total question-and-answer pairs:** 40.
- **Purpose:** Explore personal experiences, accessibility challenges, information needs, and planning behaviors.

The documented interviews cover a range of physical, sensory, communication, cognitive, and multiple accessibility needs.

---

## 3. Survey Findings

The survey identified several important patterns in accessibility information needs and visiting behaviors.

| Finding | Result |
|---|---:|
| Participants who avoided or changed visits due to uncertainty about accessibility | 64.7% |
| Respondents who encountered missing or inaccurate accessibility information among those who answered the relevant question | 36.4% |
| Participants who considered knowing noise levels before visiting important | 64.7% |
| Participants who found information about crowd levels, lighting, and quiet spaces useful | 79.4% |
| Participants who always or sometimes check accessibility information before visiting | 70.6% |

### Key Observations

1. Accessibility uncertainty can influence visiting decisions.
2. Missing or inaccurate information creates difficulties during visit planning.
3. Environmental conditions are an important part of the accessibility experience.
4. Users value knowing what to expect before arriving at a location.
5. Accessibility information should be clear, reliable, and easy to understand.

---

## 4. Interview Findings

The ten documented interviews identified several recurring accessibility challenges and information needs.

### 4.1 Physical Accessibility

Participants described challenges related to stairs, inaccessible entrances, limited seating, long walking distances, elevators, and accessible restrooms.

These findings support providing detailed physical accessibility information before visiting.

### 4.2 Communication Accessibility

Participants described difficulties related to audio-only announcements, unclear directions, and limited communication support.

These findings support providing captions, visual information, and clear accessibility descriptions.

### 4.3 Environmental Accessibility

Participants described how noise, crowds, lighting, and unpredictable environments can affect their visiting decisions.

These findings support providing information about noise levels, crowd levels, lighting conditions, and quiet spaces.

### 4.4 Information Reliability

Participants reported encountering incomplete, unclear, unreliable, or contradictory accessibility information across websites, social media, and reviews.

These findings support clearly distinguishing confirmed, unavailable, missing, and unverified information.

### 4.5 Information Usability

Interview responses highlighted the importance of simple language, clear icons, organized information, and easy navigation.

These findings support the accessibility and usability principles of the proposed interface.

### 4.6 Interview Summary

| Participant | Observed Pain Point | Unmet Need |
|---|---|---|
| P01 | Unreliable physical accessibility information | Step-free entrances, elevators, and accessible restrooms |
| P02 | Difficulty navigating unfamiliar places | Accessible directions and navigation assistance |
| P03 | Audio-only announcements | Captions and visual information |
| P04 | Uncomfortable sensory environments | Noise, crowd, lighting, and quiet space information |
| P05 | Stress caused by unfamiliar environments | Predictable environments and quiet spaces |
| P06 | Limited seating and mobility barriers | Seating and physical accessibility information |
| P07 | Incomplete sensory information | Clear and comparable environmental information |
| P08 | Extensive walking and standing | Seating and elevator information |
| P09 | Complicated information and confusing layouts | Simple language, clear icons, and organized information |
| P10 | Incomplete and contradictory information | Centralized and verified accessibility information |

### 4.7 Research Synthesis

The interview records reinforce the survey findings by highlighting the importance of reliable accessibility information, environmental conditions, clear communication, and accessible interface design.

Some participants identified additional needs, including accessible parking, tactile paths, audio assistance, sign-language interpretation, walking distance information, and navigation support.

These additional needs are potential future improvements and are not included in the current nine-feature implementation.

---

## 5. User Needs and Behaviors

### 5.1 Reliable Accessibility Information

Users need clear, reliable, and understandable accessibility information before deciding whether to visit a place or event.

### 5.2 Physical Accessibility

The approved project scope includes:

- Wheelchair access.
- Elevator access.
- Accessible bathrooms.
- Accessible seating.

### 5.3 Communication Accessibility

The approved project scope includes:

- Captions or visual information.

### 5.4 Environmental Accessibility

The approved project scope includes:

- Noise levels.
- Crowd levels.
- Lighting conditions.
- Quiet spaces.

These nine accessibility features align with the approved project requirements and the feature identifiers defined in `rules.py`.

### 5.5 Visiting Decisions and Planning Behaviors

The research indicates that:

- Accessibility uncertainty can influence visiting decisions.
- Users check websites, photographs, reviews, and other sources before visiting.
- Environmental information can help users prepare for different conditions.
- Incomplete or contradictory information can make planning more difficult.
- Reliable information supports more informed visiting decisions.

---

## 6. Research Alignment with Project Requirements

### FR-01 — Display Accessibility Information

The finding that 64.7% of participants avoided or changed visits due to uncertainty about accessibility supports the need to display clear and relevant accessibility information.

Interview responses also highlighted the importance of providing specific accessibility details instead of general accessibility descriptions.

### FR-02 — Search for Places and Events

The research identified difficulties in finding accessibility information across different sources.

Providing a search function supports users in discovering places and events and reviewing relevant accessibility information more easily.

### FR-03 — Display Environmental Information

The survey findings indicate that:

- 64.7% considered knowing noise levels before visiting important.
- 79.4% found information about crowd levels, lighting, and quiet spaces useful.

The interviews further highlighted the importance of environmental conditions when planning visits.

These findings support displaying environmental accessibility information within place and event profiles.

### FR-04 — Identify Missing or Unverified Accessibility Information

The finding that 36.4% of respondents who answered the relevant question encountered missing or inaccurate accessibility information supports clearly identifying incomplete or unverified details.

Interview responses also highlighted the importance of accurate, updated, and verified information.

Missing or unverified information must not be presented as confirmed information.

### Requirements Traceability

| Research Need | Functional Requirement | User Story |
|---|---|---|
| Reliable accessibility information before visiting | FR-01 | US-01 |
| Information about environmental conditions | FR-03 | US-02 |
| Easier discovery of places and events | FR-02 | US-03 |
| Awareness of missing or unverified information | FR-04 | US-04 |

---

## 7. Alignment with Business Rules

The research findings support the accessibility rules implemented in `rules.py`.

### 7.1 Main Rule — FR-01 / US-01

**Reference Function:** `is_place_suitable()`

- A place is considered suitable only when at least one accessibility need is selected and all selected accessibility needs are confirmed.
- If any selected accessibility need is not confirmed, the place is not considered suitable.
- An empty list of accessibility needs is rejected as invalid input.

This rule supports personalized visiting decisions based on individual accessibility requirements.

### 7.2 Special Rule — FR-04

**Reference Function:** `should_show_warning()`

- A warning is displayed when at least one expected accessibility feature is missing or unverified.
- No warning is displayed when there are zero missing or unverified expected features.
- Unavailable and not applicable statuses do not trigger this warning by themselves.

This rule supports transparency and helps prevent users from relying on incomplete or unverified information.

### 7.3 Information Statuses

The project uses five approved accessibility information statuses.

| Status | Meaning |
|---|---|
| `confirmed` | The feature is confirmed to be available. |
| `unavailable` | The feature is confirmed to be unavailable. |
| `unverified` | The feature information has not been verified. |
| `missing` | Information about the feature is missing. |
| `not_applicable` | The feature does not apply to the place or event. |

Suitability results and information warnings are evaluated independently.

A place may meet all selected accessibility needs while still containing missing or unverified information about another accessibility feature.

---

## 8. Research Alignment with UI/UX Design

The research findings informed the proposed interface design of Can I Go?.

The design supports:

- Selection of personal accessibility needs.
- Browsing and searching for places and events.
- Clear presentation of the nine approved accessibility features.
- Readable accessibility information statuses.
- Personalized suitability results.
- Independent warnings for missing or unverified information.
- Simple language and recognizable icons.
- Clear and understandable navigation.

The Lovable prototype demonstrates these design concepts through a standalone interactive user interface.

When no accessibility needs are selected, personalized suitability should not be evaluated.

The prototype is independent of the Python implementation in the GitHub repository.

---

## 9. Research Ethics and Privacy

The project follows the approved research ethics principles.

### Informed Consent

Participants should understand the purpose of the research and voluntarily agree to participate.

### Anonymity

Participant identities must not appear in publicly available research documentation.

Participant codes are used instead of personal names.

### Secure Data Handling

Survey responses and interview records should be stored securely.

### Data Minimization

Only information necessary for the research should be collected.

### Sensitive Information

The research must not collect unnecessary identifying or sensitive information, including:

- Full names.
- Identification numbers.
- Phone numbers.
- Exact addresses.
- Passwords.
- Medical records.
- Detailed health information.
- Personal photographs.

### Confidentiality

Personal experiences must not be published in a way that identifies participants. Any direct quotations intended for publication must be covered by appropriate participant consent.

### Information Reliability

Unverified accessibility information must never be presented as confirmed information.

---

## 10. Research Limitations

The research has several limitations:

- The survey collected 35 responses, of which 34 were eligible.
- The documented qualitative research included 10 participants.
- The sample sizes may not represent the wider target population.
- Research findings are based on self-reported experiences and perceptions.
- The percentage related to missing or inaccurate information applies only to respondents who answered the relevant survey question.
- Some interview questions directly introduced the proposed application, which may have influenced participant responses.
- The research does not include an independent accessibility audit of individual locations.
- Accessibility requirements vary between individuals.
- Some accessibility needs identified during interviews fall outside the current project scope.
- The standalone prototype does not establish that all accessibility and usability requirements have been achieved.

### Measurable Project Target

At least 80% of tested users should be able to determine whether a place or event meets their accessibility needs by the end of prototype testing.

This percentage represents a project target rather than an achieved testing result.

---

## 11. Conclusion

The survey and interview findings highlight the importance of reliable, detailed, and understandable accessibility information for people with disabilities and their caregivers.

Participants identified challenges related to physical accessibility, communication support, environmental conditions, information reliability, and usability.

These findings support the four approved functional requirements, the nine approved accessibility features, and the business rules implemented in `rules.py`.

The research provides a foundation for the requirements and UI/UX design of Can I Go?, emphasizing accessibility, transparency, usability, and informed decision-making.
