# Planning notes — 012 shared container props

Notes from the maintainer for whoever plans and builds this feature. The build answers each one by name.

## Start from the prototype

The prototype is on the branch `prototype-provide-inject`. It adds `{% provide "name" prop … %}` for a container's template and `{% inject "name" "prop" %}` (one value, usable as a `<c-vars>` default) or `{% inject "name" as var %}` (all shared values) for the components inside it, wires tabs, drawer and megamenu, and carries the tests that settled the design: nesting, a component in between, a project wrapper that shares and one that does not, generated defaults worked out once, `only`, context isolation, `<c-component is>`, and the loud error. Build test-first from the spec; the prototype is evidence, not code to copy unread.

## Package utilities belong in utils

"Why call it provide.py? These are package utilities and belong in a utils.py or a utils/ sub package." The code that reads django-cotton's render state lives in the package's utilities module, not in a module named after the feature.

## Take every suggestion made while the feature was discussed

"Take all those suggestions on board and make this happen. Update any components that might benefit from the new behavior." That covers:

- The fieldset shares its id, so controls inside it point `aria-describedby` at its description and errors.
- `join` makes the components inside it add `join-item` themselves.
- Cap `django-cotton` below 3.0, because the package depends on its internals.
- Survey every component for others that benefit. The survey's answer is in the spec: the fieldset also shares a new `name` with its radios; accordion, `dock.item`, and the form controls that render several elements are out, each for the reason the spec gives.

## Keep every read of django-cotton's internals in one place

The prototype reads `cotton_data["stack"]`, `Attrs`, `CottonVarsNode.extract_vars` and `CottonComponentNode._candidate_template_paths`. None of them is documented by django-cotton. Keep them behind one class in the utilities module so a django-cotton change is fixed in one file, and give that class a test that fails loudly, naming django-cotton, if the render state stops looking the way it expects.
