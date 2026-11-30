import numpy as np

from biogripper.sim.ik import Pose, fk, reachable, solve


def test_roundtrip_random_configurations():
    rng = np.random.default_rng(1)
    for _ in range(10):
        q = rng.uniform(-np.pi, np.pi, 6)
        pos, z = fk(q, 150.0)
        r = solve(Pose(tuple(pos + [0, 0, 0.75]), tuple(z)), 150.0)
        assert r.ok and r.pos_err_m < 1e-3
        p2, z2 = fk(r.q, 150.0)
        assert np.linalg.norm(p2 - pos) < 1e-3 and float(z2 @ z) > np.cos(np.deg2rad(1))


def test_out_of_reach_and_offset_monotone():
    assert reachable(150.0, [Pose((2.0, 0.0, 0.75))]) == [False]
    pose = Pose((0.70, 0.0, 1.18))          # the validator's placeholder pose
    assert reachable(150.0, [pose]) == [True]
    assert reachable(260.0, [pose]) == [False]


def test_platform_height_shifts_the_workspace():
    pose = Pose((0.70, 0.0, 1.18))
    assert reachable(260.0, [pose], platform_height_m=0.85) == [True]
