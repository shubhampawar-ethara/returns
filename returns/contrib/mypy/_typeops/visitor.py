from collections.abc import Iterable
from mypy.typeops import erase_to_bound
from mypy.types import AnyType, CallableType, DeletedType, ErasedType, Instance, LiteralType, NoneType, Overloaded, PartialType, ProperType, TupleType, TypedDictType, TypeOfAny, TypeType, TypeVarType, UnboundType, UninhabitedType, UnionType, get_proper_type
from mypy.types import Type as MypyType
from returns.contrib.mypy._consts import TYPED_KINDN
_LEAF_TYPES = (UnboundType, AnyType, NoneType, UninhabitedType, ErasedType, DeletedType, TypeVarType, PartialType)

def translate_kind_instance(typ: MypyType) -> ProperType:
    """
    We use this ugly hack to translate ``KindN[x, y]`` into ``x[y]``.

    This is required due to the fact that ``KindN``
    can be nested in other types, like: ``List[KindN[...]]``.

    We will refactor this code after ``TypeTranslator``
    is released in ``mypy@0.800`` version.
    """
    pass

def _translate_types(types: Iterable[MypyType]) -> list[MypyType]:
    pass

def _process_kinded_type(kind: Instance) -> ProperType:
    """Recursively process all type arguments in a kind."""
    pass