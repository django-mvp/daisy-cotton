### Fixed

- Nineteen components (the breadcrumbs, dock, menu, steps, tabs, megamenu, link, navbar, footer navigation and code mockup line) no longer pick up a page variable named like one of their attributes when the caller leaves that attribute out. Each declared attribute now has a default.

### Changed

- The component gallery types the breakpoint attributes of the footer, join, drawer, menu and steps as a choice of breakpoints, as it already does for the divider, so the drawer's `open="lg"` can be tried in its own entry.
- The component gallery gives the breadcrumbs, dock and avatar group entries example content, replaces the broken images in the avatar group and list entries, and shows an icon-only button, menu entry and dock item with their `aria-label`, a dropdown panel holding a form, a FAB with a tooltip, an empty badge, a coloured loading indicator and a text skeleton.

### Fixed

- The README says that an alert's `delay` hides it only when it is `dismissible`; the swap, carousel and fieldset gallery entries describe how to build a theme toggle, why the carousel's links do not work in the inline preview, and how to wrap a long description or error line; and the icon decision record lists the components that draw an icon correctly.
