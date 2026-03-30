from typing import TypeAlias
from mypy.plugin import FunctionContext, MethodContext
CallableContext: TypeAlias = FunctionContext | MethodContext