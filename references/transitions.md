# Transitions

Each pattern folder holds one `transitions.json`. The file is a JSON list. Each entry records one animated change of one state of the sketch.

## Required keys

Each entry holds these keys.

- `label` (string): the state id that the change belongs to. The id must equal one `data-state` in a sketch file of the pattern.
- `element` (string): a CSS selector that names the element that changes.
- `duration` (number): the time of the change, in milliseconds.
- `delay` (number): the wait before the change starts, in milliseconds.
- `easing` (string): the easing of the change, such as `cubic-bezier(0.4, 0, 0.2, 1)`.
- `measurement` (string): `measured` when the value was read from the source, or `estimated` when the designer chose it.

Each entry names its change with one of these two keys, and it may hold both:

- `property` (string or null): a CSS property that transitions, such as `opacity`.
- `animation` (string or null): a CSS animation name, such as `sketch-motion-open`.

At least one of `property` and `animation` must be present and not null.

## Optional keys

- `trigger` (string): the user action that starts the change, such as `choose a metric`. It is optional. A change that the source plays on load has no trigger.
- `feedback_duration` (number): the time that a feedback toast stays, in milliseconds.
- `feedback_measurement` (string): `measured` or `estimated` for `feedback_duration`.
- `reduced_motion_duration` (number): the time of the change with reduced motion, in milliseconds.
