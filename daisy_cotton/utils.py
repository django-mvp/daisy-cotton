"""Package utilities. Sharing a container component's props with the components inside it.

A container declares what it shares, under a name, with ``{% provide %}`` in its
own template. A component inside it reads one of those props with
``{% inject %}``. The nearest container providing that name wins, so wrappers,
nesting and project components that stand in for a container all work.

This is the only module that reads django-cotton's render state. Cotton keeps
it in the undocumented ``cotton_data["stack"]``: one entry per component being
rendered, each holding the component's name (``key``) and its ``Attrs``.
"""

from __future__ import annotations

import weakref
from typing import Any

from django.template import Node
from django.template.loader import select_template
from django_cotton.templatetags._component import CottonComponentNode
from django_cotton.templatetags._vars import CottonVarsNode


class InjectError(LookupError):
    """A component asked for a prop its container does not provide.

    Not a TemplateSyntaxError: Cotton catches that one inside a <c-vars>
    default and prints the tag as text, which would hide the mistake.
    """


class ProvideNode(Node):
    """Declares, at the top level of a component template, the props it shares."""

    def __init__(self, name: str, keys: tuple[str, ...]):
        self.name = name
        self.keys = keys

    def render(self, context) -> str:
        return ""


class Provided:
    """The props one container shares. Falsy when no container was found."""

    def __init__(self, frame: dict | None = None, node: ProvideNode | None = None, context=None):
        self._frame = frame
        self._node = node
        self._context = context

    def __bool__(self) -> bool:
        return self._frame is not None

    def __getitem__(self, key: str) -> Any:
        if self._frame is None:
            return ""
        if key not in self._node.keys:
            raise InjectError(
                f"<c-{self._frame['key']}> provides {self._node.name!r} with "
                f"{', '.join(self._node.keys) or 'no props'}, not {key!r}."
            )
        return _resolve(self._frame, key, self._context)

    def get(self, key: str, default: Any = "") -> Any:
        value = self[key]
        return default if value is None else value


_provide_cache: "weakref.WeakKeyDictionary[Any, list[ProvideNode]]" = weakref.WeakKeyDictionary()
_vars_cache: "weakref.WeakKeyDictionary[Any, list[CottonVarsNode]]" = weakref.WeakKeyDictionary()


def _template(frame: dict, context):
    """The compiled template of the component on this stack frame."""
    paths = CottonComponentNode._candidate_template_paths(frame["key"], frame["attrs"].dict.get("is"))
    cache = context.render_context.setdefault("daisy_cotton.provide", {})
    if paths not in cache:
        cache[paths] = select_template(paths).template
    return cache[paths]


def _top_level(template, cls, cache) -> list:
    nodes = cache.get(template)
    if nodes is None:
        nodes = cache[template] = [n for n in template.nodelist if isinstance(n, cls)]
    return nodes


def _resolve(frame: dict, key: str, context) -> Any:
    attrs = frame["attrs"]
    # 1. Written on the container's tag in the page.
    if key in attrs.dict:
        return attrs.dict[key]
    # 2. The container's own template is already rendering: its props are a
    #    context layer whose "attrs" is this very Attrs object.
    for layer in reversed(context.dicts):
        if layer.get("attrs") is attrs:
            return layer.get(key)
    # 3. The container is still rendering its slot, before its <c-vars> ran.
    #    Work its default out now and write it onto the container's attributes,
    #    so the container and every later child see the same value (a generated
    #    id is generated once). A key named in <c-vars> stays out of {{ attrs }}.
    for vars_node in _top_level(_template(frame, context), CottonVarsNode, _vars_cache):
        values = vars_node.extract_vars(context, attrs, frame["slots"])
        accessible = key.replace("-", "_")
        if accessible in values:
            attrs[key] = values[accessible]
            return values[accessible]
    return None


def find(context, name: str) -> Provided:
    """The nearest enclosing component that provides ``name``."""
    stack = context.get("cotton_data", {}).get("stack", [])
    # Skip the frame of the component asking.
    for frame in reversed(stack[:-1]):
        # Remember what each container provides on its own stack entry, so its
        # template is looked up once per container rather than once per child.
        provides = frame.get("daisy_cotton_provides")
        if provides is None:
            provides = frame["daisy_cotton_provides"] = {
                node.name: node for node in _top_level(_template(frame, context), ProvideNode, _provide_cache)
            }
        if name in provides:
            return Provided(frame, provides[name], context)
    return Provided()
