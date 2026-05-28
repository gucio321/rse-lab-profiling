#!/usr/bin/env python3
from random import random as u01
pi = lambda n : 4 * sum(abs(u01() + 1j * u01()) < 1 for _ in range(n)) / n

if "pytest" in str(__loader__):
    import pytest
    import math
    from random import seed

    @pytest.mark.parametrize("n", (pytest.param(1, marks=pytest.mark.xfail(strict=True)), pytest.param(100,
                                                                                                       marks=pytest.mark.xfail(strict=True)), int(10e4)))
    def test_pi(n):
        seed(44)

        actual = pi(n)

        assert(abs(math.pi - actual) / math.pi < .01)
