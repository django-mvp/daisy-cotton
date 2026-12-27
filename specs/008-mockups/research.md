# FS-008 research

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/004-layout-components/research.md (the opening; from R1, its first sentence, the table's header and its mockup row; R8 whole, which also stays in FS-004)

Each section below keeps its own numbers. An R-number naming a section of research, a D-number, and an FR-, SC- or US-number belong to old specification 004 (layout components, written for issue #13), which is now FS-004 for layout and FS-008 for mockups; this folder holds its mockup share. A T-number names a task in 004's task list, and a code such as SPEC-001, ARCH-001, ACC-001 or LAY-001 a finding of the review the decision records. A file the text names on its own (`plan.md`, `spec.md`) belonged to 004's folder. Where the text names another old specification, the number is the new specification that holds it: FS-003 is the navigation components (old specification 003), and an R- or D-number after it is still 003's own, kept in FS-003's research or decisions. An "Article" is an article of `CONSTITUTION.md`. Issue and pull request numbers are this repository's: #11 is the issue for the gallery annotations and linter (FS-009), and #101 the pull request for the navigation components (FS-003). "Main" means the main branch as it stood when the text was written. Sections about the layout components are kept whole where they also bear on the mockups; the layout components themselves are FS-004. What the code does now, where it differs, is in [decisions.md](decisions.md), "Where the code differs".

## Where the evidence comes from

From 004.

Evidence behind the plan. Third-party behaviour is cited from what this repository resolves: django-cotton 2.6.1 and django-cotton-gallery 1.0.0 in `.venv/lib/python3.13/site-packages/`, and daisyUI 5.7.46, the build `https://cdn.jsdelivr.net/npm/daisyui@5` serves to the demo (`demo/templates/django_cotton_gallery/_extra_head.html`).

## daisyUI's class names for the mockups

From 004.

### R1. daisyUI 5 class names for this feature

Read from the served `daisyui.css` (5.7.46):

| Component | Classes |
|---|---|
| mockup | `mockup-browser`, `mockup-browser-toolbar`, `mockup-code`, `mockup-phone`, `mockup-phone-camera`, `mockup-phone-display`, `mockup-window` |

## Checking accessibility

From 004.

### R8. The accessibility check (SC-004) runs against the running gallery

Same setting as FS-003 (its research R7 and D5): Playwright and Chromium are available locally through the shared test bundle, CI has no browser step and adding one means editing `.github/workflows/tests.yml`, which this work did not do in this repository. The check runs once, against every gallery entry this feature touches, with axe-core loaded into each preview and a scripted keyboard walk of the drawer: Tab reaches the toggle, Space opens and closes it, the opener shows an outline while the toggle has focus. The result goes in the pull request's test evidence. The suite asserts what rendered markup can show: roles, names, `aria-hidden`, `tabindex`, `alt`.
