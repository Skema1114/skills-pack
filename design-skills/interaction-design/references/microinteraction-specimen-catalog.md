# Microinteraction Specimen Catalog

A practical implementation catalog of **52 code-drawn UI micro-interactions** organized into three cohesive layers: **Loaders (16)**, **Tab Bar Transitions (6)**, and **Tiny Taps (30)**. All interactions should be built in code (CSS, SVG, Canvas, or spring physics) rather than static GIFs/videos, and every animation must respect `prefers-reduced-motion`.

---

## 1. Loader Specimen — 16 States (`enter → loading → done`)

> *"Your loader is the most-watched screen in your app. Make it worth watching."*

Treat loaders as a unified specimen — **16 variations of one state-machine component**, not 16 unrelated widgets.

### Lifecycle Contract
Every loader must implement three explicit states:
1. **`enter`**: crisp entrance (< 150ms) so immediate responses never flicker on <100ms loads.
2. **`loading`**: continuous, rhythmic loop (`thinking...`, progress percentage, or motion).
3. **`done` / `exit`**: purposeful resolution morphing into confirmation (e.g., `"Done"`, checkmark, or restoring button label like `"Export"`).

### Visual Direction (Specimen Default)
- **Dark canvas**: pure/near-black surface with **one primary accent** (e.g., electric blue) and crisp white state labels.
- **Timing**: keep motion rhythmic and smooth; avoid erratic speed changes.

### The 16 Loader Patterns

| # | Name | Mechanism | Best Context | Priority |
|---|---|---|---|---|
| 1 | **Comet Ring** | Circular arc with tapered trail opacity | General async views, page boot | Medium |
| 2 | **Elastic Dots** | Sequenced dots with squash-and-stretch bounce | Inline waiting, chat/AI thinking | **High (start here)** |
| 3 | **Liquid Fill** | Rising wave/fill inside circle or container + % | Uploads, downloads, sync progress | **High (start here)** |
| 4 | **Odometer** | Rolling numeric digits (`00%` → `100%`) with vertical mask | Quantitative progress, onboarding | **High (start here)** |
| 5 | **Skeleton Sweep** | Diagonal/horizontal shimmer across layout placeholders | Feeds, cards, initial screen load | **High (start here)** |
| 6 | **Halftone Blob** | Morphing dot-matrix / metaball grid | AI generation, creative tools | Low |
| 7 | **Tilted Orbit** | Elliptical 3D-tilted ring with orbiting node | Background sync, connection setup | Medium |
| 8 | **Pulse Bars** | Equalizer-style vertical bars oscillating in phase | Audio, processing, streaming | **High (start here)** |
| 9 | **Check Morph** | Spinner ring strokes morphing into a checkmark (`Done`) | Form submit, payment confirmation | **High (morph phase)** |
| 10 | **Button Morph** | CTA pill collapses to spinner and expands back to `"Done"` | Primary action buttons (`Export`) | **High (morph phase)** |
| 11 | **Hourglass Flip** | Geometric hourglass draining and rotating 180° | Longer queues, batch jobs | Low |
| 12 | **Infinity Trace** | Continuous figure-eight stroke-dashoffset loop | Continuous background sync | Medium |
| 13 | **Card Shuffle** | Stacked cards cycling front-to-back with depth scale | Deck/feed loading, AI suggestions | Medium |
| 14 | **Grid Ripple** | Matrix of cells pulsing outward from center | Matrix/dashboard computation | Medium |
| 15 | **Thinking Text** | Shimmering gradient sweep over `"Thinking..."` label | LLM / agent reasoning states | **High** |
| 16 | **Newton's Cradle** | Two outer spheres transferring momentum through center | Playful waiting screens | Low |

**Recommended build order:** Start with the reusable core (**Elastic Dots, Pulse Bars, Liquid Fill, Odometer, Skeleton Sweep, Thinking Text**), then add state-resolving morphs (**Check Morph, Button Morph**).

---

## 2. Tab Bar Navigation — 6 Blueprint Animations

Navigation transitions operate on two states per tab (**`active`** vs **`inactive`**) and should complete within **200–350ms** without blocking rapid consecutive taps.

| # | Pattern | Motion Spec & Parameters | Implementation Notes |
|---|---|---|---|
| 1 | **Sliding Pill** | Spring **`k = 19`**, damping **`ζ = 0.55`**, velocity-driven horizontal stretch | Pill travels to target tab and stretches proportionally to travel velocity before settling. **Best all-around default.** |
| 2 | **Liquid Bulge** | SVG `feGaussianBlur` + `feColorMatrix` alpha threshold (gooey filter) | Blurs bar and indicator circle, then sharpens alpha edge so shapes melt and separate smoothly. |
| 3 | **Floating Notch** | Ball hops along parabolic arc above bar; bar path bends inward to cradle notch; label fades in last | Sequenced 3-beat choreography: ball arc → bar bend → label reveal. |
| 4 | **Icon Fill** | Radial fill expanding from icon center + icon scale **`pop 1.3x`** | Lightweight, high-clarity active feedback with zero layout shift. **High reusability.** |
| 5 | **Expanding Label** | Active pill widens first → sibling icons slide aside → label slides in | Use `layout` / FLIP positioning so adjacent icons shift smoothly without clipping. |
| 6 | **Bubble Float** | **7 particles** spawn at icon, rise over **`0.6s`**, scale slightly, and pop | Playful accent; reserve for celebratory or consumer-facing tabs and respect `reduced-motion`. |

**Recommended build order:** Start with **Sliding Pill** and **Icon Fill**; add **Expanding Label** for text-heavy bars and **Liquid Bulge** / **Floating Notch** for signature consumer apps.

---

## 3. Tiny Taps — 30 Everyday Micro-Interactions

Each interaction is a small, self-contained cell providing immediate tactile/visual feedback on user input.

### Visual Direction (Light Grid Variant)
- **Crisp light surface**: white cards, thin black/high-contrast border, **one signature accent** (e.g., vibrant red `#EF4444` or brand primary).
- **Immediate response**: feedback begins on pointer-down / gesture start (< 16–100ms), never waiting for release.

### The 30 Micro-Interaction Patterns

| Category | Patterns | Key Design Rule |
|---|---|---|
| **Toggles, Auth & Confirmations** | 2. **Day / Night**, 3. **Passcode** (dot fill + shake on error), 6. **Hold to confirm** (radial/linear fill while pressed), 14. **Show password** (eye/peek transition), 16. **Slide to unlock**, 23. **Face scan**, 30. **Done!** | Use spring-loaded feedback for destructive/irreversible confirmations (`Hold to confirm`, `Slide to unlock`). Connect `Done!` with Loader resolution state. |
| **Lists, Cards & Gestures** | 1. **Pull to refresh**, 4. **Swipe away**, 15. **Drag to sort**, 19. **Accordion**, 21. **Zoom**, 26. **Compare** (before/after divider), 27. **Flip card** (3D Y-axis) | Always pair gesture interactions (`Swipe away`, `Drag to sort`) with a visible button/menu alternative and an **Undo** path (#20). |
| **Inputs, Pickers & Forms** | 8. **Drop a file**, 9. **Voice note** (live waveform), 10. **Dial**, 17. **Pick a color**, 24. **Pick a date**, 25. **Add a tag**, 29. **Price range** (dual-thumb slider) | Show constraints and live value updates inline (`Price range`, `Add a tag`) to prevent input errors. |
| **Status, Feedback & Data** | 5. **Rate it**, 7. **Tab bar**, 11. **Toast**, 12. **Typing** (3-dot cadence), 13. **Fast charge**, 18. **Count up** (tabular numbers), 20. **Undo**, 22. **React**, 28. **Join Wi-Fi** | Keep `Toast` and `Undo` non-blocking; use `tabular-nums` for `Count up` and `Dial` so digits never jitter. |

**Recommended starter set:** `Pull to refresh`, `Toast`, `Typing`, `Hold to confirm`, `Slide to unlock`, `Show password`, and `Undo`.
