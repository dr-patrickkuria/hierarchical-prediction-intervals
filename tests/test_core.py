import numpy as np
import pytest
from hpi.core import block_index, fit_forecast, regional_interval, simulate_network


def test_blocks_are_consecutive():
    idx = block_index(np.random.default_rng(0), 50, 12, 20, 6)
    assert idx.shape == (20, 12)
    assert (np.diff(idx[:, :6]) == 1).all() and idx.max() < 50


def test_joint_is_wider_than_independent_when_shocks_are_shared():
    rng = np.random.default_rng(1)
    f, r = fit_forecast(simulate_network(rng, shared=0.8), 12)
    joint = np.diff(regional_interval(f, r, rng, "joint"), axis=0).mean()
    independent = np.diff(regional_interval(f, r, rng, "independent"), axis=0).mean()
    assert joint > 1.5 * independent


def test_unknown_method_is_rejected():
    with pytest.raises(ValueError):
        regional_interval(np.ones((2, 2)), np.ones((20, 2)), np.random.default_rng(0), "other")
