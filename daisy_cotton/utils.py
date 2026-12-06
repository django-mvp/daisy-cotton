"""Package utilities: sharing a container component's props with its components.

A container declares what it shares, under a name, with ``{% provide %}`` at the top
level of its own template. A component inside it reads one of those props with
``{% inject %}``. The nearest container providing that name wins, so wrappers, nesting
and project components that stand in for a container all work.

This is the only module that reads django-cotton's render state. Cotton keeps it in
``cotton_data["stack"]``: one entry per component being rendered, each a dict holding
the component's name (``key``), its ``Attrs`` (``attrs``) and the named slots rendered
so far (``slots``). ``django-cotton`` is capped below 3 in ``pyproject.toml`` for that
reason.
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version
from typing import Any

from django.core.exceptions import ImproperlyConfigured
from django.template import Node
from django.template.loader import select_template
from django_cotton.templatetags import Attrs
from django_cotton.templatetags._component import CottonComponentNode
from django_cotton.templatetags._vars import CottonVarsNode

PROVIDES_KEY = "daisy_cotton_provides"
VALUES_KEY = "daisy_cotton_values"


class InjectError(LookupError):
    """A component asked a container for a prop the container does not share.

    Not a ``TemplateSyntaxError``: django-cotton catches that inside a ``<c-vars>``
    default and prints the tag as text, which would hide the mistake.

    ``template_debug`` is set so Django's template debug mode leaves the error as
    it is. Debug mode annotates an error with its template, and a ``<c-vars>``
    default is rendered by django-cotton's ``InlineTemplate``, which cannot
    provide that annotation: Django would raise an ``AttributeError`` in its
    place. Django skips the annotation when the attribute is already present.
    """

    template_debug = None


class ProvideNode(Node):
    """The node ``{% provide "name" prop … %}`` compiles to.

    It renders nothing. When the container's template renders it, it records the
    worked-out value of each shared prop on the container's stack entry, for
    components inside the container's own template to read.
    """

    def __init__(self, name: str, props: tuple[str, ...]):
        self.name = name
        self.props = props

    def render(self, context) -> str:
        """Record the shared props' values on the container's stack entry."""
        stack = context.get("cotton_data", {}).get("stack", [])
        if stack:
            values = stack[-1].setdefault(VALUES_KEY, {})
            for prop in self.props:
                values[prop] = context.get(prop.replace("-", "_"), "")
        return ""


class Provided:
    """The props one container shares. Falsy when no container shares under the name.

    Args:
        stack: The render stack the container was found on.
        frame: The container's stack entry.
        node: The container's ``{% provide %}`` declaration.
        encloses: Whether the container is the nearest enclosing component.
    """

    def __init__(
        self,
        stack: ComponentStack | None = None,
        frame: dict | None = None,
        node: ProvideNode | None = None,
        encloses: bool = False,
    ):
        self._stack = stack
        self._frame = frame
        self._node = node
        self.encloses = encloses
        """True when the container is the nearest enclosing component."""

    def __bool__(self) -> bool:
        """Return whether a container sharing under the name was found."""
        return self._frame is not None

    def __getitem__(self, prop: str) -> Any:
        """Return one shared prop's value, or ``""`` when no container was found.

        Raises:
            InjectError: The container does not share ``prop``.
        """
        if prop == "encloses":
            # Django's template engine tries item lookup before attributes.
            return self.encloses
        if self._frame is None or self._node is None or self._stack is None:
            return ""
        if prop not in self._node.props:
            shared = ", ".join(self._node.props) or "no props"
            raise InjectError(
                f"<c-{self._frame['key']}> shares {self._node.name!r} with {shared}, "
                f"not {prop!r}."
            )
        return self._stack.resolve(self._frame, prop)

    def get(self, prop: str, default: Any = "") -> Any:
        """Return one shared prop's value, or ``default`` when it has none."""
        value = self[prop]
        return default if value is None else value


class ComponentStack:
    """Reads the components being rendered, to find a container and its shared props.

    Every read of django-cotton's render state in this package is a method of this
    class, so a change in django-cotton is fixed in one place.
    """

    def __init__(self, context):
        self.context = context
        self.entries = context.get("cotton_data", {}).get("stack", [])
        for entry in self.entries:
            if not (
                isinstance(entry, dict)
                and "key" in entry
                and isinstance(entry.get("attrs"), Attrs)
                and isinstance(entry.get("slots"), dict)
            ):
                try:
                    installed = version("django-cotton")
                except PackageNotFoundError:  # pragma: no cover
                    installed = "unknown"
                raise ImproperlyConfigured(
                    f"daisy-cotton cannot read django-cotton {installed}'s render "
                    "stack: "
                    "an entry has no key, attrs and slots. Install a django-cotton "
                    "release below 3 that daisy-cotton supports."
                )

    def find(self, name: str) -> Provided:
        """Return what the nearest enclosing component sharing under ``name`` shares.

        The component asking (the top entry) is skipped.

        Args:
            name: The name a container shares under.

        Returns:
            What that container shares, false when no container does.
        """
        for index in range(len(self.entries) - 2, -1, -1):
            frame = self.entries[index]
            node = self._provides(frame).get(name)
            if node is not None:
                return Provided(
                    self, frame, node, encloses=index == len(self.entries) - 2
                )
        return Provided()

    def _provides(self, frame: dict) -> dict[str, ProvideNode]:
        """Return the names a component shares, read from its template once."""
        provides = frame.get(PROVIDES_KEY)
        if provides is None:
            template = self._template(frame)
            provides = frame[PROVIDES_KEY] = {
                node.name: node
                for node in template.nodelist
                if isinstance(node, ProvideNode)
            }
        return provides

    def _template(self, frame: dict):
        """Return the compiled template of the component on ``frame``."""
        paths = CottonComponentNode._candidate_template_paths(
            frame["key"], frame["attrs"].dict.get("is")
        )
        cache = self.context.render_context.setdefault(PROVIDES_KEY, {})
        if paths not in cache:
            cache[paths] = select_template(paths).template
        return cache[paths]

    def resolve(self, frame: dict, prop: str) -> Any:
        """Work out one shared prop of the container on ``frame``.

        Args:
            frame: The container's stack entry.
            prop: A prop the container shares.

        Returns:
            The value written on the container's tag, else a named slot it has
            rendered, else the value it recorded while rendering its own template,
            else its ``<c-vars>`` default, else ``None``.
        """
        attrs = frame["attrs"]
        # 1. Written on the container's tag, including an empty string.
        if prop in attrs.dict:
            return attrs.dict[prop]
        # 2. A named slot the container has already rendered, or a default stored below.
        if prop in frame["slots"]:
            return frame["slots"][prop]
        # 3. Recorded when the container's own template rendered its provide tag.
        recorded = frame.get(VALUES_KEY)
        if recorded is not None and prop in recorded:
            return recorded[prop]
        # 4. Still rendering its slot: work the <c-vars> default out on a copy (class:merge
        #    writes back) and store it as a slot, which the container's own <c-vars> takes
        #    and a later named slot replaces. See ADR 0003.
        accessible = prop.replace("-", "_")
        for vars_node in self._vars_nodes(frame):
            copy = Attrs(dict(attrs.dict))
            copy._unprocessable = list(attrs._unprocessable)
            values = vars_node.extract_vars(self.context, copy, dict(frame["slots"]))
            if accessible in values:
                frame["slots"][prop] = values[accessible]
                return values[accessible]
        return None

    def _vars_nodes(self, frame: dict) -> list[CottonVarsNode]:
        """Return the top-level ``<c-vars>`` nodes of the component on ``frame``."""
        return [
            node
            for node in self._template(frame).nodelist
            if isinstance(node, CottonVarsNode)
        ]
