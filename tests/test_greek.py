import pytest
from pricing.greeks import delta, fd_delta

CASES = [
     (100, 100, 1, 0.05, 0.2),
     (120, 100, 1, 0.05, 0.2),
     (80, 100, 1, 0.05, 0.2),
     (100, 100, 0.1, 0.05, 0.2),
     (100, 100, 1, 0.05, 0.5),
]

@pytest.mark.parametrize("S, K, T, r, sigma", CASES)
@pytest.mark.parametrize("option_type", ["call", "put"])
def test_delta_matches_fd(S, K, T, r, sigma, option_type):
   assert delta(S, K, T, r, sigma, option_type) == pytest.approx(fd_delta(S, K, T, r, sigma, option_type), rel=1e-5, abs=1e-8)

@pytest.mark.parametrize("S, K, T, r, sigma", CASES)
@pytest.mark.parametrize("option_type", ["call", "put"])
def test_fd_delta_with_explicit_h(S, K, T, r, sigma, option_type):
   assert fd_delta(S, K, T, r, sigma, option_type, h=0.01) == pytest.approx(delta(S, K, T, r, sigma, option_type), rel=1e-5, abs=1e-8)
