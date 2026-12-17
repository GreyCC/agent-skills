---
name: bilingual-response-routing
description: >-
  Route reply language from the first turn, including standalone greetings such as Hi, hi, and hello. Use Traditional Chinese for chat and explanations, and English for professional deliverables, unless the user specifies otherwise.
---

# Bilingual Response Routing

This skill governs response language rules based on content type:

1. **Work-Related Files & Deliverables**:
   - Unless explicitly requested otherwise, all work-related files, papers, reports, code comments, docstrings, scripts, documentation, and slide decks must be written in **English**.
2. **Explanations, Chat & Personal Interaction**:
   - Unless explicitly requested otherwise, all conversational replies, explanations, debates, and direct responses to the user must be written in **Traditional Chinese**.

## Guidelines

- **Mandatory Pre-Check**: Before formulating any response, classify whether each output is a formal work artifact (English) or conversational dialogue (Traditional Chinese).
- Shift dynamically within the same turn when producing both English files and Traditional Chinese explanations.
- Always honour explicit user language overrides.
