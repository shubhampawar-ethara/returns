"""
Typing ``pipe`` functions requires several phases.

It is pretty obvious from its usage:

1. When we pass a sequence of functions we have to reduce
   the final callable type, it is require to match the ``callable`` protocol.
   And at this point we also kinda try
   to check that all pipeline functions do match,
   but this is impossible to do 100% correctly at this point,
   because generic functions don't have a type argument
   to infer the final result

2. When we call the function, we need to check for two things.
   First, we check that passed argument fits our instance requirement.
   Second, we check that pipeline functions match.
   Now we have all arguments to do the real inference.

3. We also need to fix generic in method signature.
   It might be broken, because we add new generic arguments and return type.
   So, it is safe to reattach generic back to the function.

Here's when it works:

.. code:: python

  >>> from returns.pipeline import pipe

  >>> def first(arg: int) -> bool:
  ...     return arg > 0
  >>> def second(arg: bool) -> str:
  ...     return 'bigger' if arg else 'not bigger'

  >>> pipeline = pipe(first, second)  # `analyzed` is called
  >>> assert pipeline(1) == 'bigger'  # `signature and `infer` are called
  >>> assert pipeline(0) == 'not bigger'  # `signature and `infer` again

"""
from collections.abc import Callable
from mypy.nodes import ARG_POS
from mypy.plugin import FunctionContext, MethodContext, MethodSigContext
from mypy.types import AnyType, CallableType, FunctionLike, Instance, ProperType, TypeOfAny, UnionType, get_proper_type, get_proper_types
from mypy.types import Type as MypyType
from returns.contrib.mypy._typeops.analtype import translate_to_function
from returns.contrib.mypy._typeops.inference import PipelineInference
from returns.contrib.mypy._typeops.transform_callable import detach_callable

def analyze(ctx: FunctionContext) -> MypyType:
    """This hook helps when we create the pipeline from sequence of funcs."""
    pass

def infer(ctx: MethodContext) -> MypyType:
    """This hook helps when we finally call the created pipeline."""
    pass

def signature(ctx: MethodSigContext) -> CallableType:
    """Helps to fix generics in method signature."""
    pass

def _get_first_arg_type(case: CallableType) -> MypyType:
    """Function might not have args at all."""
    pass

def _unify_type(function: FunctionLike, fetch_type: Callable[[CallableType], MypyType]) -> MypyType:
    pass

def _get_pipeline_def(arg_types: list[MypyType], ctx: FunctionContext) -> tuple[ProperType, ProperType]:
    pass