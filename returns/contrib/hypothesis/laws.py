import dataclasses
import inspect
from collections.abc import Callable, Iterator
from contextlib import ExitStack, contextmanager
from typing import Any, TypeVar, final, overload
import pytest
from hypothesis import given
from hypothesis import settings as hypothesis_settings
from hypothesis import strategies as st
from hypothesis.strategies._internal import types
from typing_extensions import Self
from returns.contrib.hypothesis.containers import strategy_from_container
from returns.contrib.hypothesis.type_resolver import StrategyFactory, strategies_for_types
from returns.primitives.laws import Law, Lawful
Example_co = TypeVar('Example_co', covariant=True)

@final
@dataclasses.dataclass(frozen=True)
class Settings:
    """
    Settings for the law tests.

    This sets the context for each generated law test, by temporarily
    registering strategies for various types and passing any ``hypothesis``
    settings.

    Any settings passed by the user will override the value from
    :func:`default_settings`.
    """
    settings_kwargs: dict[str, Any]
    use_init: bool
    container_strategy: StrategyFactory | None
    type_strategies: dict[type[object], StrategyFactory]

    def __post_init__(self) -> None:
        """Check that the settings are mutually compatible."""
        if self.use_init and self.container_strategy is not None:
            raise AssertionError('Expected only one of `use_init` and `container_strategy` to be truthy')

    def __or__(self, other: Self) -> Self:
        """Merge the two settings, preferring values from `other`."""
        return Settings(settings_kwargs=self.settings_kwargs | other.settings_kwargs, use_init=self.use_init | other.use_init, container_strategy=self.container_strategy if other.container_strategy is None else other.container_strategy, type_strategies=self.type_strategies | other.type_strategies)

def default_settings(container_type: type[Lawful]) -> Settings:
    """Return default settings for creating law tests.

    We use some special strategies by default, but
    they can be overridden by the user if needed:

    - ``TypeVar``: We need to make sure that the values generated behave
      sensibly when tested for equality.

    - ``collections.abc.Callable``: We need to generate pure functions,
      which are not the default.

    Note that this is `collections.abc.Callable`, NOT `typing.Callable`. This
    is because, at runtime, `typing.get_origin(Callable[[int], str])` is
    `collections.abc.Callable`. So, this is the type we should register with
    `hypothesis`.
    """
    pass

@overload
def check_all_laws(container_type: type[Lawful[Example_co]], *, container_strategy: StrategyFactory[Example_co], settings_kwargs: dict[str, Any] | None=None, type_strategies: dict[type[object], StrategyFactory] | None=None) -> None:
    pass

@overload
def check_all_laws(container_type: type[Lawful[Example_co]], *, settings_kwargs: dict[str, Any] | None=None, use_init: bool=False) -> None:
    pass

def check_all_laws(container_type: type[Lawful[Example_co]], *, settings_kwargs: dict[str, Any] | None=None, use_init: bool=False, container_strategy: StrategyFactory[Example_co] | None=None, type_strategies: dict[type[object], StrategyFactory] | None=None) -> None:
    """
    Function to check all defined mathematical laws in a specified container.

    Should be used like so:

    .. code:: python

      from returns.contrib.hypothesis.laws import check_all_laws
      from returns.io import IO

      check_all_laws(IO)

    You can also pass different ``hypothesis`` settings inside:

    .. code:: python

      check_all_laws(IO, settings_kwargs={'max_examples': 100})

    Note:
        Cannot be used inside doctests because of the magic we use inside.

    See also:
        - https://sobolevn.me/2021/02/make-tests-a-part-of-your-app
        - https://mmhaskell.com/blog/2017/3/13/obey-the-type-laws

    """
    pass

def pure_functions_factory(thing) -> st.SearchStrategy:
    """Factory to create pure functions."""
    pass

def type_vars_factory(thing: type[object]) -> StrategyFactory:
    """
    Strategy factory for ``TypeVar`` objects.

    We ensure that values inside strategies are self-equal.
    For example, ``float('nan')`` does not work for us.
    """
    pass

@contextmanager
def clean_plugin_context() -> Iterator[None]:
    """
    We register a lot of types in `_entrypoint.py`, we need to clean them.

    Otherwise, some types might be messed up.
    """
    pass

def _clean_caches() -> None:
    pass

def _create_law_test_case(container_type: type[Lawful], interface: type[Lawful], law: Law, *, settings: Settings) -> None:
    pass

def _run_law(container_type: type[Lawful], law: Law, *, settings: Settings) -> Callable[[st.DataObject], None]:
    pass

def _types_to_strategies(container_type: type[Lawful], settings: Settings) -> dict[type[object], StrategyFactory]:
    """Return a mapping from type to `hypothesis` strategy."""
    pass

def _container_mapping(container_type: type[Lawful], settings: Settings) -> dict[type[object], StrategyFactory]:
    """Map `container_type` and its interfaces to the container strategy."""
    pass

def _strategy_for_container(container_type: type[Lawful], settings: Settings) -> StrategyFactory:
    pass