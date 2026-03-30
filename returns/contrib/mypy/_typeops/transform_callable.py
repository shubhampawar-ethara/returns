from typing import ClassVar, final
from mypy.nodes import ARG_OPT, ARG_POS, ARG_STAR, ARG_STAR2, ArgKind
from mypy.typeops import get_type_vars
from mypy.types import AnyType, CallableType, FunctionLike, Overloaded, TypeOfAny, TypeVarType
from mypy.types import Type as MypyType
from returns.contrib.mypy._structures.args import FuncArg

def proper_type(case_functions: list[CallableType]) -> FunctionLike:
    """Returns a ``CallableType`` or ``Overloaded`` based on case functions."""
    pass

@final
class Intermediate:
    """
    Allows to build a new callable from old one and different options.

    For example, helps to tell which callee arguments
    was already provided in caller.
    """
    _positional_kinds: ClassVar[frozenset[ArgKind]] = frozenset((ARG_POS, ARG_OPT, ARG_STAR))

    def __init__(self, case_function: CallableType) -> None:
        """We only need a callable to work on."""
        self._case_function = case_function

    def with_applied_args(self, applied_args: list[FuncArg]) -> CallableType:
        """
        By calling this method we construct a new callable from its usage.

        This allows use to create an intermediate callable with just used args.
        """
        pass

    def with_signature(self, new_args: list[FuncArg]) -> CallableType:
        """Smartly creates a new callable from a given arguments."""
        pass

    def with_ret_type(self, ret_type: MypyType) -> CallableType:
        """Smartly creates a new callable from a given return type."""
        pass

    def _applied_positional_args(self, applied_args: list[FuncArg]) -> list[FuncArg]:
        pass

    def _applied_named_args(self, applied_args: list[FuncArg]) -> list[FuncArg]:
        pass

@final
class Functions:
    """
    Allows to create new callables based on two existing ones.

    For example, one can need a diff of two callables.
    """

    def __init__(self, original: CallableType, intermediate: CallableType) -> None:
        """We need two callable to work with."""
        self._original = original
        self._intermediate = intermediate

    def diff(self) -> CallableType:
        """Finds a diff between two functions' arguments."""
        pass

def detach_callable(typ: CallableType) -> CallableType:
    """
    THIS IS A COPY OF `mypy.checker.detach_callable` FUNCTION.

    THE ONLY PURPOSE WE'VE COPIED IS TO GUARANTEE A DETERMINISTIC FOR OUR
    TYPE VARIABLES!
    AS YOU CAN SEE, WE ORDER THE TYPE VARS BY THEIR APPEARANCE SEQUENCE.
    """
    pass