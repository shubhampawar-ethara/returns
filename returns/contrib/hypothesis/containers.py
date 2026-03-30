from __future__ import annotations
from collections.abc import Callable
from typing import TYPE_CHECKING, Any, TypeVar
from hypothesis import strategies as st
if TYPE_CHECKING:
    from returns.primitives.laws import Lawful

def strategy_from_container(container_type: type[Lawful], *, use_init: bool=False) -> Callable[[type], st.SearchStrategy]:
    """
    Creates a strategy from a container type.

    Basically, containers should not support ``__init__``
    even when they have one.
    Because, that can be very complex: for example ``FutureResult`` requires
    ``Awaitable[Result[a, b]]`` as an ``__init__`` value.

    But, custom containers pass ``use_init``
    if they are not an instance of ``ApplicativeN``
    and do not have a working ``.from_value`` method.
    For example, pure ``MappableN`` can do that.

    We also try to resolve generic arguments.
    So, ``Result[_ValueType, Exception]``
    will produce any value for success cases
    and only exceptions for failure cases.
    """
    pass
_FirstType = TypeVar('_FirstType')
_SecondType = TypeVar('_SecondType')

def _get_type_vars(thing: type):
    pass