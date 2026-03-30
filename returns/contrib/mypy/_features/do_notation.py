from typing import Final
from mypy.maptype import map_instance_to_supertype
from mypy.nodes import Expression, GeneratorExpr, TypeInfo
from mypy.plugin import MethodContext
from mypy.subtypes import is_subtype
from mypy.typeops import make_simplified_union
from mypy.types import AnyType, CallableType, Instance, TypeOfAny, UnionType, get_proper_type
from mypy.types import Type as MypyType
_INVALID_DO_NOTATION_SOURCE: Final = 'Invalid type supplied in do-notation: expected "{0}", got "{1}"'
_LITERAL_GENERATOR_EXPR_REQUIRED: Final = 'Literal generator expression is required, not a variable or function call'
_IF_CONDITIONS_ARE_NOT_ALLOWED: Final = 'Using "if" conditions inside a generator is not allowed'

def analyze(ctx: MethodContext) -> MypyType:
    """
    Used to handle validation and error types in :ref:`do-notation`.

    What it does?

    1. For all types we ensure that only a single container type
       is used in a single do-notation. We don't allow mixing them.
    2. For types with error types (like ``Result``),
       it inferes what possible errors types can we have.
       The result is a ``Union`` of all possible errors.
    3. Ensures that expression passed into ``.do`` method is literal.
    4. Checks that default value is provided
       if generator expression has ``if`` conditions inside.

    """
    pass

def _do_notation(expr: GeneratorExpr, type_info: TypeInfo, default_return_type: Instance, ctx: MethodContext) -> MypyType:
    pass

def _try_fetch_error_type(type_info: TypeInfo, seq: Expression, ctx: MethodContext) -> MypyType | None:
    pass

def _extract_error_type(typ: MypyType, type_info: TypeInfo) -> tuple[bool, MypyType | None]:
    pass

def _decide_error_type(typ: Instance) -> MypyType | None:
    pass

def _check_if_conditions(expr: GeneratorExpr, ctx: MethodContext) -> None:
    pass