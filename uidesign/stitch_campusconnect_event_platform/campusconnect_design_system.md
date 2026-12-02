---
name: "CampusConnect"
description: "A crisp, student-first campus event discovery and registration design system built on an 8px grid, slate-white surfaces, and vibrant violet accents."
---

## Overview

CampusConnect is a modern university event discovery and registration platform built for students who want to find, evaluate, and RSVP to campus workshops, hackathons, and club meetups in seconds. The visual language is **Modern & Crisp** — grounded in high-clarity Light Slate surfaces (`#F8FAFC`), Dark Navy typography (`#111827`), and an energetic Violet primary brand accent (`#6D5EF8`) that guides focus toward primary registration actions without visual clutter.

## Colors

The palette pairs high-contrast neutral slate surfaces with a focused Violet brand identity (`#6D5EF8`) and clear semantic status signals for seat availability and registration confirmation.

- **Brand Violet (`#6D5EF8`):** Used for primary brand accents, active category chips, and primary call-to-action containers (`primary-container`). For small text links and AA-compliant high-contrast actions on white, use `light-primary` (`#5442DE`).
- **Light Slate & Navy Neutrals:** `#F8FAFC` forms the application canvas (`surface` / `background`), `#FFFFFF` elevates cards (`surface-container-lowest`), `#111827` anchors primary headings and body (`on-surface`), and `#475569` supports secondary metadata (`on-surface-variant`).
- **Semantic Status:** Emerald Green (`#10B981` / `success`) signals confirmed registrations and available seats, while Coral (`#F97360` / `danger`) highlights full-capacity warnings and urgent seat limits. Color is always paired with an icon or text label.

```yaml
colors:
  brand-violet: "#6D5EF8"
  success: "#10B981"
  on-success: "#052E22"
  success-container: "#ECFDF5"
  on-success-container: "#065F46"
  danger: "#F97360"
  on-danger: "#450E07"
  danger-container: "#FFF1EE"
  on-danger-container: "#9A2B1D"
  light:
    primary: "#5442DE"
    on-primary: "#FFFFFF"
    primary-container: "#6D5EF8"
    on-primary-container: "#FFFFFF"
    primary-soft: "#EEF2FF"
    on-primary-soft: "#3730A3"
    secondary: "#475569"
    on-secondary: "#FFFFFF"
    secondary-container: "#F1F5F9"
    on-secondary-container: "#1E293B"
    background: "#F8FAFC"
    on-background: "#111827"
    surface: "#F8FAFC"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F1F5F9"
    surface-container: "#E2E8F0"
    surface-container-high: "#CBD5E1"
    on-surface: "#111827"
    on-surface-variant: "#475569"
    outline: "#64748B"
    outline-variant: "#E2E8F0"
  dark:
    primary: "#C5C0FF"
    on-primary: "#2600A1"
    primary-container: "#6D5EF8"
    on-primary-container: "#FFFFFF"
    primary-soft: "#2D2767"
    on-primary-soft: "#E4DFFF"
    secondary: "#CBD5E1"
    on-secondary: "#1E293B"
    secondary-container: "#334155"
    on-secondary-container: "#F1F5F9"
    background: "#0F172A"
    on-background: "#F8FAFC"
    surface: "#0F172A"
    surface-container-lowest: "#1E293B"
    surface-container-low: "#1E293B"
    surface-container: "#334155"
    surface-container-high: "#475569"
    on-surface: "#F8FAFC"
    on-surface-variant: "#CBD5E1"
    outline: "#94A3B8"
    outline-variant: "#334155"
```

## Typography

CampusConnect uses **Red Hat Display** for geometric, approachable headlines and **Radio Canada Big** for highly legible body copy, metadata, and UI controls. **Fira Code** is reserved for student IDs, event codes, and tabular timestamps.

```yaml
typography:
  display-lg:
    fontFamily: "Red Hat Display"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 48px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Red Hat Display"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 36px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Red Hat Display"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: -0.3px
  headline-lg-mobile:
    fontFamily: "Red Hat Display"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
    letterSpacing: -0.2px
  headline-md:
    fontFamily: "Red Hat Display"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.2px
  headline-sm:
    fontFamily: "Red Hat Display"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.1px
  title-md:
    fontFamily: "Radio Canada Big"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Radio Canada Big"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "Radio Canada Big"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Radio Canada Big"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Radio Canada Big"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Radio Canada Big"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.2px
  mono-sm:
    fontFamily: "Fira Code"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0px
```

## Layout & Spacing

The layout uses a **Fixed-Max-Width Fluid Grid** (1280px max container width on desktop, collapsing cleanly to 2 columns on tablet and 1 column on mobile) built strictly on an **8px spacing grid** (`8px`, `16px`, `24px`, `32px`). Page-level sections separate by `32px` or `48px`, card grids use `24px` gutters, and internal card padding uses `24px` (with `16px` between stacked elements).

```yaml
spacing:
  xs: 8px
  sm: 16px
  md: 24px
  lg: 32px
  xl: 48px
  page-x: 24px
```

## Elevation & Depth

CampusConnect uses **Low-Contrast Outlines & Clean Surface Separation**. Cards sit on `#FFFFFF` (`surface-container-lowest`) over the `#F8FAFC` (`surface`) canvas, framed by crisp `1px` `outline-variant` (`#E2E8F0`) borders and subtle `shadow-sm` depth. Interactive hover states elevate gently with border tinting (`light-primary-container`) rather than heavy drop shadows.

## Shapes

Corner radii follow a clear two-tier hierarchy: `12px` (`md`) for all event cards, confirmation panels, and media containers; `8px` (`DEFAULT`) for buttons, search inputs, and icon badges; and `9999px` (`full`) for category filter chips, status pills, and user avatar/email pills.

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  full: 9999px
```

## Motion & Micro-interaction

Interactions are crisp and immediate. Buttons and filter chips transition color and subtle transform within `150ms` (`ease-out`), while cards and confirmation panels settle smoothly without decorative looping animations.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

- **Tone of voice:** Welcoming, clear, and campus-authentic — never bureaucratic or overly hyped.
- **Capitalisation:** Title Case for event titles and navigation items ("Explore Events", "My Registrations"); Sentence case for headlines ("Find your next campus experience.") and descriptions.
- **Action labels:** Clear verb-first actions ("Register Now", "View Details →", "Go to My Registrations").
- **Date & Capacity formatting:** Consistent short month + day + year (`Apr 12, 2025` or `12 Nov` where specified) and explicit seat counts (`8 seats left`).

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Chip** → `@components/chip.html` — `chip-action`, `chip-input`, `chip-with-icon`
- **Searchbar** → `@components/searchbar.html` — `searchbar-standard`, `searchbar-with-suggestions`
