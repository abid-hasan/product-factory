# Design language — <App name>

## সংক্ষেপে (Bangla, for the checkpoint)
- কেমন ফিল:
- মূল রং আর ফন্ট:
- কোন অ্যাপ থেকে কী শেখা, কোথায় নিজেদের মতো:

## Principles (3–5, each with a "so we do X, not Y")

## Tokens
### Colour (light / dark) — role-based names: primary, onPrimary, surface, surfaceVariant, outline, error, success …
### Typography — family per script (Latin, Bangla, …), scale: display, title L/M/S, body L/M/S, label
### Spacing — 4-pt scale
### Radius, elevation, borders
### Motion — durations and curves; what animates and what never does

## Components
For each: anatomy, sizes, states (default, pressed, focused, disabled, error, loading), light + dark.
Buttons · inputs · list rows · checkbox/complete control · chips · sheets · dialogs · snackbars · empty states · navigation.

## Screens (every P0 screen)
For each: purpose, layout top → bottom, components used, empty/loading/error states, primary action.

## Responsive and platform rules
- Phone, tablet, desktop breakpoints and what changes at each.
- Desktop: keyboard shortcuts, hover states, window min size, right-click menus where natural.
- iOS/macOS vs Android/Windows: what adapts (back gesture, date pickers, haptics), what stays brand-consistent.

## Accessibility
Contrast AA minimum, tap targets ≥ 48 dp, screen-reader labels, text scaling to 200 %.

## Icon
App icon concept; `docs/product/assets/icon.svg`.
