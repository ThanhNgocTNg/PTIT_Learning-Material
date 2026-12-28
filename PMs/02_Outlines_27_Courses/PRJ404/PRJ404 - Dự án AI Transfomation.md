---
name: session_reading_compiler
description: Synchronize master session reading hub (reading_all.html) with modern light theme, Rikkei Education branding, redundant header stripping, and opacity-based iframe positioning for crisp Mermaid rendering. Target output language is 100% Accented Vietnamese.

---

# Session Reading Compiler Skill — Rikkei Education Standards

## 1. Core Architectural & Visual Directives

> [!IMPORTANT]
> **LIGHT THEME & SESSION READING HUB DIRECTIVES (`reading_all.html`):**
>
> 1. **Bright Light Theme & Rikkei Education Branding**:
>    - Master Hub interface of `reading_all.html` MUST use a clean white background (`#f8fafc` / `#ffffff`), with the top Header featuring the **Official Rikkei Education Logo**: `https://rikkei.edu.vn/wp-content/uploads/2025/09/Logo.png`.
> 2. **Opacity-Based Viewport Positioning (Prevent Mermaid Render Crashes)**:
>    - **FORBIDDEN TO USE `display: none` ON LESSON IFRAMES**: Using `display: none` sets bounding boxes to zero (`getBBox() = 0x0`), causing Mermaid 10.9.6 rendering engine to crash with `Syntax error in text`.
>    - **MANDATORY TO USE CSS OPACITY & Z-INDEX**:
>      ```css
>      .viewport-panel {
>        flex: 1;
>        height: 100%;
>        background: #ffffff;
>        position: relative;
>      }
>      .lesson-fr