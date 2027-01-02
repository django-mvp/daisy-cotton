# Feature Specification: Components inside a container take its name or id without repeating it

**Feature Branch**: `012-shared-container-props`

**Created**: 2026-12-06

**Status**: Draft

**Serves**: G3 · **Roadmap**: — · **Depends on**: —

**Input**: Issue #185, "Components inside a container take its name or id without repeating it": a developer gives a group name or an id once, on the component that contains the others, and the components inside it use that value. A developer writing their own components can share their component's props with the components inside it the same way. A value written on the inner component always wins, and an inner component used on its own works exactly as it does today.

## Scope

Several daisy-cotton components only work inside another one, and are linked to it by a value the page author repeats on every child: the radio tabs inside `tabs` share a name, a `drawer.button` repeats its drawer's id, every `megamenu.item` repeats its megamenu's id. A mistyped copy breaks the link between elements that keyboard and screen reader users depend on, and nothing reports it.

This feature lets a **container** share some of its props with the components inside it. The developer writes the value once, on the container:

| Container | Shares | Components inside it that use it |
|---|---|---|
| `tabs` | `name` | `tabs.tab` takes it as its radio group name |
| `drawer` | `id` | `drawer.button` opens that drawer |
| `megamenu` | `id` | `megamenu.item` builds its panel id from it |
| `form.fieldset` | `id`, and a new `name` | the form controls inside it point `aria-describedby` at the fieldset's description and errors; `form.radio` takes the name as its group name |
| `join` | that it is a join | `button`, `form.input` and `form.select` take daisyUI's `join-item` class |

The same mechanism is public: a developer writing a component in their own project declares what it shares with one template tag, and a component inside it reads a shared value with another. A project's own component can stand in for one of daisy-cotton's containers by sharing under the same name.

**This widens the package's scope by one item.** The README's *Scope & philosophy* lists what the package is: one Cotton component for each base daisyUI component, and the component listing command. The two template tags are a third item, and the README says so. The package still depends on Django and django-cotton alone (Article XI).

Out of scope:

- An accordion container. Accordion items share a name with each other, but there is no component that contains them, and adding one is a new component, not this feature.
- `dock.item` inside a drawer. A dock item becomes a drawer toggle only when given `toggle`, so taking the drawer's id by default would turn every dock item inside a drawer into a toggle.
- Form controls that render several elements (`form.rating`, `form.filter`, `form.otp`, `form.calendar`). Their description belongs on their own group, not on each element inside it.
- Proposing the mechanism to django-cotton.

## Clarifications

### Session 2026-12-06

- Q: Which value wins when both the container and the component inside it give one? → A: The component's own. The shared value only fills a prop the page did not set on the inner component, so every page that works today renders the same.
- Q: Which container counts when containers are nested? → A: The nearest one that shares under the name asked for. Components between them, of any kind, do not change the answer, and a component between them that happens to have a prop of the same name (a `card` with an `id` inside a `drawer`) is ignored.
- Q: Does a container share only what is written on its tag, or its defaults too? → A: Its defaults too. When the page does not set a shared prop, the inner component gets the container's default. A default that is generated afresh each time it is worked out (a unique id) is worked out once, and the container and every component inside it get the same value.
- Q: Does a container share all of its props? → A: No. A container shares only the props it names, under a name it chooses. A component can only read what a container shares, and asking for a prop the container does not share is an error that names what it does share, never a silent empty value.
- Q: How does a project's own component stand in for one of daisy-cotton's containers? → A: By sharing under the same name. A project component that wraps `tabs` and shares its `name` under the name `tabs` is a tabs container to every `tabs.tab` inside it. A project component that wraps `tabs` without sharing is not, because the tabs inside it are rendered before the wrapper's own template puts a `tabs` round them.
- Q: Which components take `join-item` inside a join? → A: `button`, `form.input` and `form.select`, the components daisyUI's join documentation shows as join items. Only a component whose nearest enclosing component is the join takes it: a button inside a dropdown inside a join is part of the dropdown, not of the join.
- Q: Which form controls inside a fieldset point at its description and errors? → A: The controls that render one form element: `form.input`, `form.select`, `form.textarea`, `form.checkbox`, `form.radio`, `form.toggle`, `form.range` and `form.file_input`. Each points at the description when the fieldset has one and at the errors when it has them, only when the fieldset has an id, and only when the page did not give the control its own `aria-describedby`.
- Q: Why does the fieldset share a name with radios but not checkboxes? → A: Radios inside one fieldset are one group of choices by definition. Checkboxes inside one fieldset are as often several separate fields as one, so sharing a name with them would merge fields the page meant to keep apart. A fieldset with no name shares none, and its radios work as they do today.
- Q: Does the fieldset still put `name` on its own element? → A: Yes. `name` is a valid attribute of a fieldset element, and a page that already sets it keeps the same markup.
- Q: Does `drawer.button` still need `drawer`, and `megamenu.item` still need `megamenu`? → A: Not inside their container. Both stay needed outside it, where there is nothing to take the value from, and their documentation says so.
- Q: What does a component written for this mechanism need in its template? → A: The template tags must be loaded on the template's first line. django-cotton moves `<c-vars>` to the top of the template, above any `{% load %}` that is not already first, so a tag used in a `<c-vars>` default is otherwise not loaded. The developer documentation says so, with the error a developer sees when it is missed.
- Q: Which django-cotton releases does it support? → A: 2.9 and later in the 2.x line, the package's present floor. The mechanism reads django-cotton's render state, which no django-cotton release documents, so the package caps django-cotton below 3.0, and a later release that changes that state is a defect in this package.
- Q: Does a fieldset named slot that comes after the controls count? → A: Its description or errors are referenced only when given as attributes, or as named slots written before the controls. django-cotton renders the slot content in source order, before the fieldset's own template, so a named slot written after the controls does not exist yet when they render. The fieldset's documentation says so.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A developer writes a group name or id once, on the container (Priority: P1)

A developer building a settings page writes `<c-tabs name="settings">` and fills it with radio tabs, a drawer with `<c-drawer id="nav">` and a button inside it, and a fieldset with an id, a description and a group of radios. They write each value once. Every tab joins the same radio group, the button opens the drawer, the radios share the fieldset's name and announce its description, and the buttons inside a join are joined, without the developer copying a value onto any child.

**Why this priority**: This is the whole point for anyone using the package. Today every one of these values is copied onto every child by hand, and a mistyped copy fails silently for the users who rely on it.

**Independent Test**: Render each container with children that set nothing, children that set their own value, children with another component between them and the container, and children with no container at all, and compare the markup with what the page asked for.

**Acceptance Scenarios**:

1. **Given** `<c-tabs name="settings">` with two `tabs.tab` children that set no name, **When** the page renders, **Then** both tabs are radio inputs named `settings`, and the tabs element itself carries no `name` attribute.
2. **Given** a `tabs.tab` with its own `name` inside `<c-tabs name="settings">`, **When** the page renders, **Then** that tab keeps its own name.
3. **Given** `<c-tabs>` with no name, **When** the page renders, **Then** its tabs render as they do today.
4. **Given** a tooltip between a `tabs` and its `tabs.tab`, **When** the page renders, **Then** the tab still takes the tabs' name.
5. **Given** a `tabs` with a name inside a tab of another `tabs` with a different name, **When** the page renders, **Then** each tab takes the name of the nearest `tabs`.
6. **Given** a `drawer.button` with no `drawer` inside `<c-drawer id="nav">`, with a `card` with `id="profile"` between them, **When** the page renders, **Then** the button opens the drawer `nav`.
7. **Given** `megamenu.item` children with no `megamenu` inside `<c-megamenu id="site">`, **When** the page renders, **Then** each item's button and panel use `site` as the megamenu id.
8. **Given** a `form.fieldset` with an id, a description and errors, holding a `form.input` and a `form.select` that set no `aria-describedby`, **When** the page renders, **Then** each control's form element is described by the fieldset's description and its errors.
9. **Given** a fieldset with an id and a description but no errors, **When** the page renders, **Then** its controls are described by the description alone. **Given** a fieldset with no id, **Then** its controls carry no `aria-describedby`.
10. **Given** a control with its own `aria-describedby` inside a fieldset with an id, **When** the page renders, **Then** the control keeps its own.
11. **Given** `<c-form.fieldset name="plan">` holding three `form.radio` children that set no name, **When** the page renders, **Then** the three radios are named `plan`, and the fieldset element carries `name="plan"`.
12. **Given** a fieldset with a name holding `form.checkbox` children, **When** the page renders, **Then** the checkboxes take no name from it.
13. **Given** a `join` holding a `button`, a `form.input` and a `form.select`, **When** the page renders, **Then** each one carries the `join-item` class once, including one that already passed `class="join-item"`.
14. **Given** a `join` holding a `dropdown` whose content holds a `button`, **When** the page renders, **Then** that button does not carry `join-item`.
15. **Given** a `tabs.tab`, a `drawer.button` with a `drawer`, a `megamenu.item` with a `megamenu`, a form control or a `button` used with no container round it, **When** the page renders, **Then** it renders as it does today.

---

### User Story 2 - A developer shares their own component's props with the components inside it (Priority: P2)

A developer writing their project's own components builds a `site_tabs` that puts the project's usual classes round daisy-cotton's `tabs`. They mark it as sharing its `name` under the name `tabs`, and every `tabs.tab` inside it joins the group as it would inside `tabs`. They then build a pair of their own, a `stepper` and a `stepper.step`, and have each step read the stepper's id, including the id the stepper generates when the page gives none.

**Why this priority**: The containers in story 1 are built on this, and a project that wraps or extends them needs it to keep them working. It comes second because a developer who only uses the package's own components never touches it.

**Independent Test**: In the test suite's own components, declare containers that share props, with and without defaults, generated defaults, wrappers, nesting and every way django-cotton can render a component, and read the shared values from components inside them.

**Acceptance Scenarios**:

1. **Given** a project component that shares its `name` under the name `tabs` and renders `tabs` round its slot, **When** a page puts `tabs.tab` children inside it with a name on the project component, **Then** the tabs take that name.
2. **Given** a project component that renders `tabs` round its slot but shares nothing, **When** a page puts `tabs.tab` children inside it, **Then** the tabs render as they do with no container.
3. **Given** a container that shares a prop whose default is a generated id, **When** a page renders it with two components inside it and one inside its own template, and sets no id, **Then** the container and all three components get the same generated id.
4. **Given** a component that asks a container for a prop the container does not share, **When** the page renders, **Then** rendering fails with an error naming the container, the name it shares under and the props it shares.
5. **Given** a component that asks for a shared name no enclosing container provides, **When** the page renders, **Then** it gets an empty value for a single prop, and a value that tests false for all of them.
6. **Given** a component that reads all of a container's shared props at once, **When** the page renders, **Then** it can read each one by name in its template.
7. **Given** a container rendered by name through `<c-component is="…">`, a component inside it marked `only`, or a project with django-cotton's context isolation turned on, **When** the page renders, **Then** the shared values reach the components inside it the same way.
8. **Given** the developer documentation, **When** a developer follows its example to build a container and a component inside it, **Then** the example renders as documented, and the page says the tag library must be loaded on the template's first line.

---

### Edge Cases

- A component inside a container's own template, rather than in the slot the page fills, reads the container's values the same way, and gets the same generated value the container uses.
- A shared prop the page sets to an empty string is an empty string, not a missing value: the inner component gets the empty string and does not fall back to the container's default.
- A shared prop given as a dynamic attribute (`:name="form_prefix"`) reaches the inner component as the value it resolves to, not as text.
- A fieldset description or errors given as a named slot written after the controls is not referenced by them, because it is rendered after them.
- Two containers sharing under the same name, one inside the other, never leak into each other: each component reads the nearest.
- A component used through django-cotton's `{% cotton %}` tag syntax rather than `<c-…>` behaves the same.

## Requirements *(mandatory)*

### Functional Requirements

**Sharing and reading**

- **FR-001**: A component template MUST be able to declare that the component shares a named set of its props, under a name it chooses, with the components inside it. *(US1, US2)*
- **FR-002**: A component template MUST be able to read one shared prop as the default of one of its own props, so a value the page writes on the component wins and the shared value fills the prop otherwise. *(US1, US2)*
- **FR-003**: A component template MUST be able to read all of a container's shared props at once, as a value that tests false when no container shares under that name. *(US2)*
- **FR-004**: A shared value MUST come from the nearest enclosing component that shares under the name asked for, ignoring every other component between them, including one that has a prop of the same name. *(US1, US2)*
- **FR-005**: A shared prop the page did not set on the container MUST be the container's own default, and a default worked out when it is read MUST be worked out once, so the container and every component inside it get the same value. *(US2)*
- **FR-006**: Asking for a prop a container does not share MUST fail rendering with an error naming the container, the name it shares under and the props it shares. Asking under a name no container shares MUST give an empty value. *(US2)*
- **FR-007**: Shared values MUST reach components inside a container in its slot and in its own template, through `<c-…>` tags and the `{% cotton %}` tag, through `<c-component is="…">`, inside components marked `only`, and with django-cotton's context isolation on or off. *(US2)*

**daisy-cotton's containers**

- **FR-008**: `tabs` MUST accept a `name` and share it, and `tabs.tab` MUST take it as its name when it has none of its own. *(US1)*
- **FR-009**: `drawer` MUST share its `id`, and `drawer.button` MUST take it as its `drawer` when it has none of its own. `drawer` stays required on a `drawer.button` outside a drawer. *(US1)*
- **FR-010**: `megamenu` MUST share its `id`, and `megamenu.item` MUST take it as its `megamenu` when it has none of its own. *(US1)*
- **FR-011**: `form.fieldset` MUST share its `id`, whether it has a description and whether it has errors. `form.input`, `form.select`, `form.textarea`, `form.checkbox`, `form.radio`, `form.toggle`, `form.range` and `form.file_input` inside a fieldset with an id MUST point `aria-describedby` on their form element at the fieldset's description and errors, each only when the fieldset renders it, unless the page gave the control its own `aria-describedby`. *(US1)*
- **FR-012**: `form.fieldset` MUST accept a `name`, render it on the fieldset element and share it, and `form.radio` MUST take it as its name when it has none of its own. No other control takes it. *(US1)*
- **FR-013**: `join` MUST share that it is a join, and `button`, `form.input` and `form.select` MUST carry the `join-item` class, once, when their nearest enclosing component is a join. *(US1)*
- **FR-014**: Every component this feature changes MUST render exactly as it does today when used outside its container, and when the page sets the shared value on it. *(US1)*

**Package**

- **FR-015**: The package MUST support django-cotton 2.9 and later within the 2.x line, and its dependency on django-cotton MUST be capped below 3.0. *(US1, US2)*
- **FR-016**: The README MUST document the two template tags in a developer section with a working example of a container and a component inside it, state that the tag library is loaded on the template's first line, and name the tags in *Scope & philosophy* as an item that is not a component. Each changed component's annotations MUST say which value it shares or takes. CONTEXT.md MUST define *container*, *share* and *read a shared value*. *(US1, US2)*
- **FR-017**: The feature MUST add no runtime dependency beyond Django and django-cotton. *(US1, US2)*

### Key Entities

- **Container**: a component that shares some of its props, under a name, with the components inside it.
- **Shared name**: the name a container shares under (`tabs`, `drawer`, `fieldset`, `join`). It belongs to the role, not to the component, so a project component can share under a daisy-cotton container's name.
- **Shared prop**: one prop a container names in its declaration. Its value is what the page wrote on the container, or the container's default.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Every existing test of the components this feature changes passes unchanged.
- **SC-002**: For every container in the table under *Scope*, a page that writes the value once renders the same linked markup as the same page with the value copied onto every child.
- **SC-003**: The component gallery's lint reports no missing or stale annotation for any changed component.
- **SC-004**: Rendering 200 tabs that take their name from `tabs` costs no more than twice as long as rendering 200 tabs that each set it.
- **SC-005**: The package's runtime dependencies are unchanged apart from the cap on django-cotton, and `deptry` passes.

## Assumptions

- django-cotton renders a component's slot content before the component's own template, in every 2.x release from 2.9, which is why a container's shared values must be readable before its template runs.
- daisyUI's join, fieldset and tabs markup stays as it is in the daisyUI release the package targets today.
- A page that already copies values onto every child keeps working, so no host project has to change to upgrade.
