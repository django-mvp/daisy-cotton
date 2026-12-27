# FS-010 planning notes

Built from:

- https://github.com/django-mvp/daisy-cotton/blob/ce5176971985fd2c325bf23b49a669d7caf34225/specs/011-component-listing/planning-notes.md (all of it)

These are 011's planning notes, word for word, grouped by topic. 011 is the old specification for listing the Cotton components a project can use, written for issue #171, now FS-010; "this feature" means that work. Each note was answered by name when the feature was planned: the answers are in [research.md](research.md), "The planning notes, answered".

## Reading the annotations and finding the components

From 011.

Suggestions from the maintainer for whoever builds this feature. The build answers each one by name.

### Look at django-cotton-gallery first

The annotation style our components use came from django-cotton-gallery, which reads it to show a gallery of components. It may have utility functions worth copying or using as inspiration for reading the annotations and for finding the components.

## The output

From 011.

### Keep the output small

The main reader is a coding agent, and everything the command prints stays in its context for the rest of its session. The list should stay one short line per component, and the full documentation should appear only when asked for by name.
