# ADR 0003 — Containers share props through django-cotton's render stack

**Status:** accepted

## Decision

A container component declares, at the top level of its template, the props it shares and the name it shares them under: `{% provide "tabs" name %}`. A component inside it reads one with `{% inject "tabs" "name" %}`, usually as a `<c-vars>` default, or all of them with `{% inject "tabs" as tabs %}`. The nearest enclosing component that shares under that name wins.

The tags read django-cotton's render stack (`cotton_data["stack"]`), which django-cotton maintains but does not document. Every read of it, and of `Attrs`, `CottonVarsNode` and the template-path helper, is a method of `ComponentStack` in `daisy_cotton/utils.py`. A stack entry of an unexpected shape raises `ImproperlyConfigured` naming the installed django-cotton, and the package requires django-cotton below 3.

A shared prop the page did not set is the container's `<c-vars>` default. It is worked out on a copy of the container's attributes and stored as one of the container's named slots, so the container's own `<c-vars>` takes the same value (a generated id is made once) and a named slot the page writes later still replaces it.

## Why

django-cotton renders a component's slot before its own template, so a component inside a container cannot see the container's context, and django-cotton offers no other way to read it. Looking a container up by its component name fails for a wrapper that passes its slot through, which renders before the wrapper's template puts the container round it. Looking up the nearest ancestor with a prop of the same name (Laravel Blade's `@aware`) picks up any component in between that happens to have an `id` or `name`. Declaring what is shared, under a name a project's own component can also use, is the shape Vue, React, Svelte and django-components settled on, and it is the only one that passed every case.

Storing a worked-out default as an attribute would override a named slot the page writes later in the container, because django-cotton lets an attribute replace a slot.

## Revisit if

- django-cotton documents a way for a component to read an enclosing component's props. Build the tags on it and delete the stack reads.
- A django-cotton release changes the render stack. `ComponentStack` is the one place to change.
