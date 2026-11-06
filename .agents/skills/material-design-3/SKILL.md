---
name: material-design-3
description: Apply current Material Design 3 guidance to PlainrootDE consumer app UI, any plainroot-ui-* project, custom widgets built on plainroot-ui, and toolkit UI behavior.
---

# Material Design 3 for PlainrootDE

Use this skill for UI work in projects under `/home/alexin/projects/LatticeDesktop`, especially consumer applications, every `plainroot-ui-*` project, new or changed `plainroot-ui` widgets, and custom or add-on widgets implemented on top of `plainroot-ui`. It also applies to `plainroot-toolkit` UI behavior. Refine the existing component collection before proposing or adding more components when that is the requested direction.

## Apply Material guidance

- Treat Material 3 as a design system and behavior reference, not a requirement to copy Android pixel dimensions or to implement every catalog item. Choose components that serve the desktop product and its users.
- Before implementing a component or changing its behavior, check the current official [Material 3 component guidance](https://m3.material.io/components) and relevant foundations for color, typography, shape, layout, motion, accessibility, and interaction states. Browse because the recommendations evolve. Prefer the component's own guidelines, specs, and accessibility notes over memory.
- Distinguish baseline Material 3 from M3 Expressive. Use the variant requested by the product or established in the project; don't silently introduce expressive motion, shapes, or styling into baseline components.
- Review the complete interaction contract: enabled, disabled, hover, focus, pressed, selected, invalid, loading, and expanded states where applicable; keyboard operation; pointer operation; accessible role, name and state; text scaling; constrained layouts; and RTL ordering and navigation.
- Always design and review the same view at three reference sizes, in this order: smartphone (390×844), tablet (768×1024), then laptop (1366×768). Treat these as logical window sizes at scale 1, not device or density detection rules. The phone and tablet sizes match the PlainrootDE debug-session presets; use a regular desktop debug session at laptop size.
- Adapt to available logical width and height, not a device name. Choose breakpoints where the content no longer fits or remains usable, and keep layouts working between the three references and while a window is resized. A reference size is a review target, not a breakpoint value.
- At phone size, preserve the primary task with a single-column or single-pane layout; move secondary navigation and supporting content into reachable destinations, sheets, or menus as appropriate. At tablet size, use available width for navigation rails or a supporting pane only when both panes remain usable. At laptop size, use persistent navigation and side-by-side work areas when they improve the task. Preserve content order, keyboard access, RTL behavior, and semantic color roles as the layout changes.
- Do not solve a narrow layout by shrinking text or controls until they become hard to use. Reflow, wrap, collapse secondary regions, and give long content its own scrolling viewport. Check both short and long content and avoid fixed minimum widths that make layout fail at the phone reference size.
- Adapt Material patterns to desktop windowing and keyboard-first use. Keep the app bar focused on the current view and its essential actions; place less frequent actions in menus. Keep application-wide options distinct from actions that only apply to the active view. Explain desktop adaptations that change a component's expected behavior.

## Work within the PlainrootDE architecture

- Read applicable `AGENTS.md` files and inspect the existing widget API, implementation, theme tokens, showcase, and consumers before editing. Reuse supported components and composition where they satisfy the guidance; avoid app-specific controls in the shared widget library.
- Treat widgets implemented in consumer or add-on projects using `plainroot-ui` as in scope too. Keep their product-specific composition in the owning project while applying the same Material guidance to the widget's visuals, states, accessibility, keyboard behavior, and RTL support.
- Keep semantic colors, spacing, shape, typography, and motion in the shared theme contract. Use paired foreground/background roles and preserve contrast. Don't hard-code theme colors or dimensions in consumer applications when a theme token or reusable widget owns that decision.
- Keep `plainroot-ui` reusable and backend-neutral. Keep application lifecycle, windows, dialogs, and event/render coordination in `plainroot-toolkit`; keep product-specific composition and behavior in the consumer app.
- Preserve versioned public C API and ownership conventions when changing shared widgets. Add a new API only when composition of existing public widgets cannot provide the needed component or behavior cleanly.
- Keep the showcase representative: when a shared component changes, update or extend its showcase example so its variants and meaningful states can be inspected.

## Refine and deliver

For a collection audit, report which current widgets match the guidance, which need behavior or visual refinement, and which are genuinely missing. Separate product priorities from the broader Material catalog; don't label every catalog item as required.

For implementation work, make the smallest complete change that satisfies the selected guideline. Add focused regression coverage when the task and applicable instructions permit it; follow the user's testing instructions. Inspect the diff, run appropriate authorized checks, and follow the repository's commit and AI-credit instructions. Preserve unrelated changes.
