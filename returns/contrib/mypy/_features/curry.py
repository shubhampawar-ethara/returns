from collections.abc import Iterator
from itertools import groupby, product
from operator import itemgetter
from typing import cast, final
from mypy.nodes import ARG_STAR, ARG_STAR2
from mypy.plugin import FunctionContext
from mypy.types import AnyType, CallableType, FunctionLike, Overloaded, TypeOfAny, get_proper_type
from mypy.types import Type as MypyType
from returns.contrib.mypy._structures.args import FuncArg
from returns.contrib.mypy._typeops.transform_callable import Intermediate, proper_type
_RawArgTree = list[list[list[FuncArg]]]

def analyze(ctx: FunctionContext) -> MypyType:
    """Returns proper type for curried functions."""
    pass

@final
class _ArgTree:
    """Represents a node in tree of arguments."""

    def __init__(self, case: CallableType | None) -> None:
        self.case = case
        self.children: list[_ArgTree] = []

@final
class _CurryFunctionOverloads:
    """
    Implementation of ``@curry`` decorator typings.

    Basically does just two things:

    1. Creates all possible ordered combitations of arguments
    2. Creates ``Overload`` instances for functions' return types

    """

    def __init__(self, original: CallableType, ctx: FunctionContext) -> None:
        """
        Saving the things we need.

        Args:
            original: original function that was passed to ``@curry``.
            ctx: function context.

        """
        self._original = original
        self._ctx = ctx
        self._overloads: list[CallableType] = []
        self._args = FuncArg.from_callable(self._original)
        self._default = cast(CallableType, self._ctx.default_return_type).copy_modified(ret_type=AnyType(TypeOfAny.implementation_artifact))

    def build_overloads(self) -> MypyType:
        """
        Builds lots of possible overloads for a given function.

        Inside we try to repsent all functions as sequence of arguments,
        grouped by the similar ones and returning one more overload instance.
        """
        pass

    def _build_argtree(self, node: _ArgTree, source: _RawArgTree) -> '_ArgTree':
        """
        Builds argument tree.

        Each argument can point to zero, one, or more other nodes.
        Arguments that have zero children are treated as bottom (last) ones.
        Arguments that have just one child are meant to be regular functions.
        Arguments that have more than one child are treated as overloads.

        """
        pass

    def _build_overloads_from_argtree(self, argtree: _ArgTree) -> None:
        """Generates functions from argument tree."""
        pass

    def _slices(self, source: list[FuncArg]) -> Iterator[list[list[FuncArg]]]:
        """
        Generate all possible slices of a source list.

        Example::

          _slices("AB") ->
            "AB"
            "A" "B"

          _slices("ABC") ->
            "ABC"
            "AB" "C"
            "A" "BC"
            "A" "B" "C"

        """
        pass