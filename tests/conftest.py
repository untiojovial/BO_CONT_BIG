"""mpmath and flint keep a global precision: give every test the one its module asks for (DPS, default 50)."""
import mpmath
import pytest
from flint import ctx


@pytest.fixture(autouse=True)
def _precision(request):
    old = mpmath.mp.dps, ctx.dps
    mpmath.mp.dps = ctx.dps = getattr(request.module, "DPS", 50)
    yield
    mpmath.mp.dps, ctx.dps = old
