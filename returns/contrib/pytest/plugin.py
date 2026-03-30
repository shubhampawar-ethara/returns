import inspect
import sys
from collections.abc import Callable, Iterator
from contextlib import ExitStack, contextmanager
from functools import partial, wraps
from types import FrameType, MappingProxyType
from typing import TYPE_CHECKING, Any, Final, TypeAlias, TypeVar, Union, final
from unittest import mock
import pytest
if TYPE_CHECKING:
    from returns.interfaces.specific.result import ResultLikeN
_ErrorsHandled: TypeAlias = dict[int, Any]
_FunctionType = TypeVar('_FunctionType', bound=Callable)
_ReturnsResultType = TypeVar('_ReturnsResultType', bound=Union['ResultLikeN', Callable[..., 'ResultLikeN']])

@final
class ReturnsAsserts:
    """Class with helpers assertions to check containers."""
    __slots__ = ('_errors_handled',)

    def __init__(self, errors_handled: _ErrorsHandled) -> None:
        """Constructor for this type."""
        self._errors_handled = errors_handled

    @staticmethod
    def assert_equal(first, second, *, deps=None, backend: str='asyncio') -> None:
        """Can compare two containers even with extra calling and awaiting."""
        pass

    def is_error_handled(self, container) -> bool:
        """Ensures that container has its error handled in the end."""
        pass

    @staticmethod
    @contextmanager
    def assert_trace(trace_type: _ReturnsResultType, function_to_search: _FunctionType) -> Iterator[None]:
        """
        Ensures that a given function was called during execution.

        Use it to determine where the failure happened.
        """
        pass

def _trace_function(trace_type: _ReturnsResultType, function_to_search: _FunctionType, frame: FrameType, event: str, arg: Any) -> None:
    pass

class _DesiredFunctionFound(BaseException):
    """Exception to raise when expected function is found."""

def pytest_configure(config) -> None:
    """
    Hook to be executed on import.

    We use it define custom markers.
    """
    pass

@pytest.fixture
def returns() -> Iterator[ReturnsAsserts]:
    """Returns class with helpers assertions to check containers."""
    pass

@contextmanager
def _spy_error_handling() -> Iterator[_ErrorsHandled]:
    """Track error handling of containers."""
    pass

def _containers_to_patch() -> list:
    pass

def _patched_error_handler(original: _FunctionType, errs: _ErrorsHandled) -> _FunctionType:
    pass

def _patched_error_copier(original: _FunctionType, errs: _ErrorsHandled) -> _FunctionType:
    pass
_ERROR_HANDLING_PATCHERS: Final = MappingProxyType({'lash': _patched_error_handler, 'map': _patched_error_copier, 'alt': _patched_error_copier})