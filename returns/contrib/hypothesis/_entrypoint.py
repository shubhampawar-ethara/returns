"""
Used to register all our types as hypothesis strategies.

See: https://hypothesis.readthedocs.io/en/latest/strategies.html

But, beware that we only register concrete types here,
interfaces won't be registered!

"""
from __future__ import annotations
from collections.abc import Callable, Sequence
from typing import TYPE_CHECKING, Any, TypeVar
if TYPE_CHECKING:
    from returns.primitives.laws import Lawful
_Inst = TypeVar('_Inst', bound='Lawful')

def _setup_hook() -> None:
    pass