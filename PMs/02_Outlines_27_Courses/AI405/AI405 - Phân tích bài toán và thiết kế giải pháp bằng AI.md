---
name: obsidian_graph_view
description: Establish cross-linked Markdown note structure (WikiLinks) compatible with Obsidian Graph View for full course curriculum visualization. Target output language is 100% Accented Vietnamese.
---

# Obsidian Graph View Generator Skill — Rikkei Education Standards

## 1. Objective & Architecture Vision
When managing large academic curricula, visualizing relationships between Sessions, Lessons, and core learning materials (Readings, Slides, Quizzes, Video Scripts, Mindmaps) is essential.

Obsidian is a powerful local knowledge management engine leveraging cross-linked Markdown notes via `[[Note Title]]` WikiLink syntax. By generating a standardized Obsidian Vault, users can launch Obsidian's **Graph View** to dynamically inspect the course knowledge map.

---

## 2. Cross-Linking Rules (WikiLink Architecture)
Every Markdown file in the Obsidian Vault MUST strictly comply with these naming and cross-linking rules:

### A. Course Homepage (`index.md`)
- Central Hub anchor node for the entire curriculum graph.
- Contains general course metadata and introduction.
- Links to all Sessions: `[[Session 01 - Tên Session]]`, `[[Session 02 - Tên Session]]`,...

### B. Session Note (`Session XX - Tên Session.md`)
- Backlink to homepage: `[[index|🏠 Trang chủ m