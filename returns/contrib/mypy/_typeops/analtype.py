from collections.abc import Sequence
from importlib.metadata import version
from types import MappingProxyType
from typing import Any, Final, Literal, overload
from mypy.checkmember import analyze_member_access
from mypy.nodes import ARG_NAMED, ARG_OPT
from mypy.types import CallableType, FunctionLike, ProperType, get_proper_type
from mypy.types import Type as MypyType
from returns.contrib.mypy._structures.args import FuncArg
from returns.contrib.mypy._structures.types import CallableContext
_KIND_MAPPING: Final = MappingProxyType({ARG_OPT: ARG_NAMED})

@overload
def analyze_call(function: FunctionLike, args: Sequence[FuncArg], ctx: CallableContext, *, show_errors: Literal[True]) -> CallableType:
    pass

@overload
def analyze_call(function: FunctionLike, args: Sequence[FuncArg], ctx: CallableContext, *, show_errors: bool) -> CallableType | None:
    pass

def analyze_call(function: FunctionLike, args: Sequence[FuncArg], ctx: CallableContext, *, show_errors: bool) -> CallableType | None:
    """
    Analyzes function call based on passed arguments.

    Internally uses ``check_call`` from ``mypy``.
    It does a lot of magic.

    We also allow to return ``None`` instead of showing errors.
    This might be helpful for cases when we run intermediate analysis.
    """
    pass

def safe_translate_to_function(function_def: MypyType, ctx: CallableContext) -> MypyType:
    """
    Transforms many other types to something close to callable type.

    There's why we need it:

    - We can use this on real functions
    - We can use this on ``@overload`` functions
    - We can use this on instances with ``__call__``
    - We can use this on ``Type`` types

    It can probably work with other types as well.

    This function allows us to unify this process.
    We also need to disable errors, because we explicitly pass empty args.

    This function also resolves all type arguments.
    """
    pass

def translate_to_function(function_def: ProperType, ctx: CallableContext) -> ProperType:
    """
    Tries to translate a type into callable by accessing ``__call__`` attr.

    This might fail with ``mypy`` errors and that's how it must work.
    This also preserves all type arguments as-is.
    """
    pass