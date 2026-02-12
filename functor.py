from __future__ import annotations
from typing import Callable, Union

class Functor:
    def __init__(self, f: Callable[[int], int]):
        self.f = f

    def __call__(self, arg: int) -> int:
        return self.f(arg)
    
    def __add__(self, other: Functor) -> Functor:
        return Functor(lambda x: self.f(x) + other.f(x))
    
    def __sub__(self, other: Functor) -> Functor:
        return Functor(lambda x: self.f(x) - other.f(x))
    
    def __mul__(self, other: Union[Functor, int]) -> Functor:
        if isinstance(other, Functor):
            return Functor(lambda x: self.f(other.f(x)))
        elif isinstance(other, int):
            return Functor(lambda x: other * self.f(x))
        
        return NotImplemented
    
    def __pow__(self, times: int) -> Functor:
        def new_f(val: int) -> int:
            for x in range(times):
                val = self.f(val)
            return val
        
        return Functor(new_f)