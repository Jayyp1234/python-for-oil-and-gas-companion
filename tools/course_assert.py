"""Structured grading assertions for the course runner.

This module is injected into every grader's namespace before
`visible_tests.py` and `hidden_tests.py` execute. It also exposes a
`FIXTURES` constant when meta.yaml provides one.

Authors should prefer `expect()` over plain `assert` whenever they have a
numeric value or want a friendly failure message - the runner renders
CheckFailed instances as a structured "expected vs got" panel instead of
a raw stack trace.
"""

from __future__ import annotations

import math
from typing import Any


class CheckFailed(AssertionError):
    """Raised by `expect` on grader failure.

    The runner inspects the exception's attributes to render a
    structured failure UI (expected, got, hint) rather than the bare
    exception message.
    """

    def __init__(
        self,
        message: str,
        *,
        expected: Any = None,
        got: Any = None,
        hint: str | None = None,
        name: str | None = None,
    ) -> None:
        super().__init__(message)
        self.expected = expected
        self.got = got
        self.hint = hint
        self.name = name

    def __str__(self) -> str:  # pragma: no cover - UI uses attrs directly
        parts = [super().__str__()]
        if self.name:
            parts.insert(0, f"[{self.name}]")
        if self.expected is not None or self.got is not None:
            parts.append(f"(expected={self.expected!r}, got={self.got!r})")
        if self.hint:
            parts.append(f"hint: {self.hint}")
        return " ".join(parts)


def _as_float(x: Any) -> float | None:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _close(actual: Any, expected: Any, tol: dict | None) -> bool:
    """Element-wise tolerance check.

    Falls through to `==` when either side isn't numeric. NumPy arrays
    are handled lazily so we don't import numpy unless we have to.
    """
    if tol is None:
        tol = {}
    abs_t = float(tol.get("abs", 0.0))
    rel_t = float(tol.get("rel", 0.0))

    af, ef = _as_float(actual), _as_float(expected)
    if af is not None and ef is not None:
        if math.isnan(af) and math.isnan(ef):
            return True
        if abs_t == 0 and rel_t == 0:
            return af == ef
        return math.isclose(af, ef, abs_tol=abs_t, rel_tol=rel_t)

    # Try numpy if available - handles arrays element-wise.
    try:
        import numpy as np

        if hasattr(actual, "shape") or hasattr(expected, "shape"):
            return bool(
                np.allclose(
                    np.asarray(actual),
                    np.asarray(expected),
                    atol=abs_t or 1e-8,
                    rtol=rel_t or 1e-5,
                    equal_nan=True,
                )
            )
    except Exception:
        pass

    return actual == expected


def expect(
    actual: Any,
    expected: Any,
    *,
    tol: dict | None = None,
    name: str = "",
    hint: str | None = None,
) -> None:
    """Assert that `actual` matches `expected`, raising CheckFailed on failure.

    Args:
        actual:   The value produced by the user.
        expected: The value the grader requires.
        tol:      Optional `{"abs": x, "rel": y}` tolerance for numeric
                  comparisons. Forwarded to `math.isclose` (scalars) or
                  `numpy.allclose` (arrays).
        name:     Short human label for this check, shown in the UI.
        hint:     Optional one-line nudge shown when the check fails.
    """
    if not _close(actual, expected, tol):
        raise CheckFailed(
            f"{name or 'check'} mismatch",
            expected=expected,
            got=actual,
            hint=hint,
            name=name or None,
        )


def expect_true(
    condition: bool,
    *,
    name: str = "",
    hint: str | None = None,
) -> None:
    """Assert that `condition` is truthy."""
    if not condition:
        raise CheckFailed(
            f"{name or 'condition'} was False",
            expected=True,
            got=bool(condition),
            hint=hint,
            name=name or None,
        )


def expect_raises(
    callable_,
    exc_type: type,
    *args,
    args_: tuple = (),
    kwargs_: dict | None = None,
    name: str = "",
    hint: str | None = None,
    **kwargs,
) -> None:
    """Assert that the call raises `exc_type`.

    Two equivalent calling conventions:

    Short form (when the callable's argument names don't collide with this
    helper's reserved `name` / `hint`):

        expect_raises(my_func, ValueError, 1, 2, x=3, name="...")

    Explicit form (always safe - needed when the callable accepts a `name=`
    or `hint=` keyword that would otherwise collide):

        expect_raises(my_func, ValueError,
                      args_=(1, 2), kwargs_={"x": 3, "name": "Alice"},
                      name="...")
    """
    final_args   = args_   if args_   else args
    final_kwargs = dict(kwargs_) if kwargs_ is not None else dict(kwargs)
    try:
        callable_(*final_args, **final_kwargs)
    except exc_type:
        return
    except Exception as other:
        raise CheckFailed(
            f"{name or 'expected'} {exc_type.__name__}, got {type(other).__name__}",
            expected=exc_type.__name__,
            got=type(other).__name__,
            hint=hint,
            name=name or None,
        )
    raise CheckFailed(
        f"{name or 'expected'} {exc_type.__name__}, no exception was raised",
        expected=exc_type.__name__,
        got="no exception",
        hint=hint,
        name=name or None,
    )


__all__ = ["expect", "expect_true", "expect_raises", "CheckFailed"]
