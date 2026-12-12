# Can I Go? — User Research Documentation

## 1. Research Overview

### Purpose of the Research

The purpose of this research is to understand the accessibility challenges people experience when visiting public places and events.

The research explores how physical accessibility, communication support, and environmental conditions influence people's decisions when choosing where to visit.

The findings help guide the development of Can I Go?, a platform designed to make accessibility information easier to discover, understand, and verify.

### Research Question

How can providing reliable accessibility and environmental information improve people's ability to plan visits to public places and events?

### Target Participants

The intended participants include:
- Individuals with physical accessibility requirements.
- Individuals with sensory sensitivities.
- Individuals who benefit from communication accommodations.
- Individuals who regularly visit public places and events.
- Caregivers and companions involved in accessibility-related planning.

---

## 2. Research Methodology

The project uses a mixed-method research approach combining quantitative and qualitative methods.

### Quantitative Research

- Method: Google Forms survey.
- Total collected responses: 35.
- Eligible responses: 34.
- Purpose: To identify accessibility concerns, information gaps, and user preferences.

### Qualitative Research

- Method: Semi-structured interviews.
- Purpose: To explore personal experiences, visiting challenges, and accessibility information needs.
- Interview results: Qualitative themes are presented as proposed areas for further investigation rather than verified interview findings.

---

## 3. Survey Findings

The survey identified several important patterns in accessibility information needs.

| Finding | Result |
|---|---:|
| Respondents who avoided or changed visits due to uncertainty about accessibility | 64.7% |
| Respondents who encountered missing or inaccurate accessibility information among those who answered the relevant question | 36.4% |
| Respondents who considered knowing noise levels before visiting important | 64.7% |
| Respondents who found information about crowd levels, lighting, and quiet spaces useful | 79.4% |
| Respondents who always or sometimes check accessibility information before visiting | 70.6% |

### Key Observations

1. Accessibility uncertainty can influence people's decisions to visit certain locations.
2. Missing or inaccurate information creates additional difficulties during visit planning.
3. Environmental conditions are an important part of the accessibility experience.
4. Users value knowing what to expect before arriving at a location.
5. Accessibility information should be easy to find and understand.

---

## 4. Interview Findings

The following are proposed qualitative themes for further investigation. They are not presented as findings from completed interviews.

### Potential Themes

**1. Uncertainty Before Visiting**

People may find it difficult to determine whether a location will meet their accessibility needs before arriving.

**2. Incomplete Accessibility Information**

General descriptions such as "accessible location" may not provide enough detail about specific facilities and accommodations.

**3. Environmental Conditions**

Noise, lighting, and crowd levels may influence whether a location is comfortable and suitable for different visitors.

**4. Lack of Centralized Information**

Accessibility details may be scattered across websites, social media pages, and other sources.

### Common Pain Points

- Difficulty finding accurate accessibility details.
- Unclear descriptions of physical accessibility features.
- Limited information about sensory environments.
- Difficulty comparing accessibility between locations.
- Uncertainty about whether published information is current.

### Unmet Accessibility Needs

- Detailed accessibility descriptions.
- Clear environmental information.
- Visible indicators for missing or unverified details.
- Easier discovery of accessible places and events.
- Information that supports planning before arrival.

---

## 5. User Needs & Behaviors

### Reliable Accessibility Information

Users need clear, accurate, and understandable information before deciding to visit a location.

### Physical Accessibility

Relevant information may include:
- Step-free entrances.
- Ramp availability.
- Elevator access.
- Accessible parking.
- Accessible restrooms.

### Communication Accessibility

Relevant information may include:
- Sign-language support.
- Written communication options.
- Availability of staff assistance.
- Clear communication about available accommodations.

### Environmental Accessibility

Users benefit from information about:
- Noise levels.
- Crowd levels.
- Lighting conditions.
- Quiet spaces.

### Visiting Decisions and Planning Behaviors

The survey suggests that:
- Accessibility uncertainty can affect visiting decisions.
- Users often check accessibility information before visiting.
- Environmental information can help users prepare for different conditions.
- Reliable information supports more informed planning.

---

## 6. Research Alignment with Requirements

### FR-01: Display Accessibility Information

The survey finding that 64.7% of respondents avoided or changed visits due to accessibility uncertainty supports displaying clear information about physical and communication accessibility.

### FR-02: Search for Places and Events

Users need an accessible way to discover places and events and review their relevant accessibility information.

This requirement supports the discovery process and helps users compare potential destinations.

### FR-03: Display Environmental Information

The survey indicates that:
- 64.7% considered knowing noise levels important.
- 79.4% found information about crowd levels, lighting, and quiet spaces useful.

This supports displaying environmental information as part of each location's accessibility profile.

### FR-04: Identify Missing or Unverified Accessibility Information

The finding that 36.4% of respondents who answered the relevant question encountered missing or inaccurate information supports identifying accessibility details that are missing or have not been verified.

This helps prevent users from confusing unavailable information with confirmed accessibility features.

### Main Rule and Special Rule

The accessibility rules should reflect two important principles:

**Main Rule: Information Transparency**

Accessibility information should be displayed clearly, and its verification status should be communicated accurately.

**Special Rule: Missing or Unverified Information**

Missing or unverified accessibility details must not be represented as confirmed information. Users should be informed when information is unavailable or requires verification.

These are proposed rule descriptions and should be checked against the actual implementation in `rules.py`.

---

## 7. Research Ethics & Privacy

The project follows these research ethics principles:

- **Informed Consent:** Participants should understand the purpose of the research and agree to participate.
- **Anonymous Responses:** Participant identities should not appear in public documentation.
- **Secure Data Handling:** Survey and interview records should be stored securely.
- **Data Minimization:** Only information necessary for the research should be collected.
- **Confidentiality:** Personal experiences should not be published in a way that identifies participants.

---

## 8. Research Limitations

The research has several limitations:

- The survey included 35 collected responses, of which 34 were eligible.
- The sample size may not represent the experiences of the wider population.
- The missing or inaccurate information percentage applies only to respondents who answered that question.
- The survey relies on self-reported experiences and perceptions.
- Qualitative interview themes have not been independently established through verified interview records.
- The research does not include an independent accessibility audit of individual locations.
- Accessibility requirements can vary between individuals, meaning a single accessibility description may not address every user's needs.

---

## 9. Conclusion

The research highlights the importance of reliable, detailed, and transparent accessibility information.

The survey findings demonstrate that uncertainty about accessibility can influence visiting decisions and that environmental information, including noise levels, crowd levels, lighting, and quiet spaces, is valuable to respondents.

These findings support the four main functional requirements of Can I Go?: displaying accessibility information, searching for places and events, displaying environmental information, and identifying missing or unverified information.

The research provides a foundation for the platform's UI/UX design, emphasizing transparency, accessibility, and informed decision-making.
