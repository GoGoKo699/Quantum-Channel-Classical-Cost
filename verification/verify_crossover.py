#!/usr/bin/env python3
"""Finite geometric checks for the uniform damping crossover."""

import json
import math
import platform

import numpy as np

from verify_dephased import channel_kraus, gap, support
from verify_science import pure


ETA_FLOOR = 0.25
MESH_CONSTANT = min(4 / math.pi**4, 4 * ETA_FLOOR / math.pi**2, 1) / 4
ATOL = 4e-12


def margin(radius, epsilon, a, b, north):
    if north:
        return epsilon + b * radius**2 + a * radius**4
    return epsilon + a + b * radius**2


def trapezoid(points, values):
    return float(np.sum(np.diff(points) * (values[:-1] + values[1:])) / 2)


def alphabet_integral(epsilon, a, b):
    # x = epsilon*(exp(t) - 1) resolves all near-zero crossovers in one grid.
    t = np.linspace(0, math.log1p(1 / epsilon), 8193)
    x = epsilon * np.expm1(t)
    integrand = (epsilon + x) / (epsilon + b * x + a * x**2)
    return trapezoid(t, integrand)


def check_contacts():
    determinant_error = support_error = 0.0
    angles = np.linspace(0, math.pi, 401)
    north = angles <= math.pi / 2
    count = 0
    for eta in (ETA_FLOOR, 0.61, 0.9, 0.9999, 1.0):
        for coherence in (0.5, 0.8, 0.98, 0.99999, 1.0):
            a = 1 - eta
            b = (1 - coherence) * (1 + coherence)
            support_gap = gap(eta, coherence, angles)
            support_error = max(support_error, float(np.max(np.abs(
                support_gap - (1 - support(eta, coherence, angles))))))
            assert np.all(support_gap[north]
                          >= MESH_CONSTANT * margin(angles[north], 0, a, b, True) - ATOL)
            south_angles = math.pi - angles[~north]
            assert np.all(support_gap[~north]
                          >= MESH_CONSTANT * margin(south_angles, 0, a, b, False) - ATOL)
            radii = []
            for population in (1e-12, 1e-7, 1e-4, 0.01, 0.1, 0.25):
                phase = 0.71j
                state = pure([math.sqrt(1 - population), np.exp(phase) * math.sqrt(population)])
                output = channel_kraus(state, eta, coherence)
                determinant = eta * (b * population * (1 - population) + a * population**2)
                determinant_error = max(determinant_error, abs(np.linalg.det(output) - determinant))
                radius = math.atan2(2 * abs(output[0, 1]), float((output[0, 0] - output[1, 1]).real))
                radii.append(radius)
                assert 0.2 * population <= radius**2 <= 5 * population
                assert np.linalg.eigvalsh(output)[0] <= 2 * determinant + ATOL
                count += 1
            assert np.all(np.diff(radii) > 0)
    assert support_error < ATOL and determinant_error < ATOL
    return {"target_states": count, "support_directions": 25 * len(angles),
            "max_support_residual": support_error, "max_determinant_residual": determinant_error}


def menu_regions(epsilon, a, b, north):
    """Store the rings of the explicit grid without expanding their azimuths."""
    upper = math.pi / 2
    floor = margin(0, epsilon, a, b, north)
    rings = []
    while upper > math.sqrt(floor):
        lower = upper / 2
        rings.append((lower, upper))
        upper = lower
    rings.append((0, upper))
    for lower, upper in rings:
        radius = math.sqrt(MESH_CONSTANT * margin(lower, epsilon, a, b, north))
        polar_intervals = max(1, math.ceil(2 * (upper - lower) / radius))
        azimuths = max(1, math.ceil(4 * math.pi * math.sin(upper) / radius))
        cover = (upper - lower) / (2 * polar_intervals) + math.pi * math.sin(upper) / azimuths
        assert cover <= radius / 2 + ATOL
        polars = np.linspace(lower, upper, polar_intervals + 1)
        yield (polars if north else math.pi - polars), azimuths


def check_menus():
    theta = np.linspace(0, math.pi, 301)
    phi = np.arange(len(theta)) * math.pi * (math.sqrt(5) - 1)
    ct = np.cos(theta)
    st = np.sin(theta)
    counts = []
    smallest_slack = math.inf
    cases = ((1.0, 1.0, 0.035), (1.0, 0.96, 0.009), (0.6, 1.0, 0.006),
             (0.6, 0.96, 0.002), (ETA_FLOOR, 0.5, 0.01))
    for eta, coherence, epsilon in cases:
        a, b = 1 - eta, (1 - coherence) * (1 + coherence)
        best = np.full_like(theta, -1)
        count = 0
        for north in (True, False):
            for polars, azimuths in menu_regions(epsilon, a, b, north):
                count += len(polars) * azimuths
                # All vertices are at these polar values and a uniform azimuth grid.
                # For each polar, the closest azimuth maximizes the dot product.
                steps = phi * azimuths / (2 * math.pi)
                azimuth_error = (steps - np.round(steps)) * (2 * math.pi / azimuths)
                ring_support = (np.cos(polars)[:, None] * ct
                                + np.sin(polars)[:, None] * st * np.cos(azimuth_error))
                best = np.maximum(best, np.max(ring_support, axis=0))
        slack = float(np.min(best - (1 - 2 * epsilon) * support(eta, coherence, theta)))
        assert slack >= -ATOL
        smallest_slack = min(smallest_slack, slack)
        counts.append(count)
    return {"angular_test_directions": len(cases) * len(theta),
            "actual_grid_label_counts": counts, "minimum_support_slack": smallest_slack}


def check_weighted_cap():
    # In this finite diagnostic C is a chosen angular-radius constant. The
    # proof supplies its relation to the Bell effect and the uniform result.
    angle_constant, cap_radius = 16, 0.005
    r = np.geomspace(1e-14, cap_radius, 32769)
    center_angles = np.geomspace(1e-12, 2 * cap_radius, 89)
    max_weight = 0.0
    comparisons = 0
    for epsilon, a, b in ((1e-16, 0, 0), (1e-14, 0.7, 0),
                          (1e-15, 0.6, 1e-6), (1e-12, 0, 1e-5)):
        f = margin(r, epsilon, a, b, True)
        outside = r > 4 * angle_constant * math.sqrt(epsilon)
        assert angle_constant * (cap_radius + math.sqrt(b)) <= 1 / 4
        for center in center_angles:
            opening = angle_constant * np.sqrt(f)
            eligible = np.abs(r - center) <= opening
            tested = outside & eligible
            assert np.all((r[tested] / 2 <= center) & (center <= 1.5 * r[tested]))
            center_margin = margin(center, epsilon, a, b, True)
            assert np.all(f[tested] / 16 <= center_margin)
            assert np.all(center_margin <= 16 * f[tested])
            # Stable spherical half-angle formula counts allowed azimuths at r.
            numerator = np.sin(opening / 2)**2 - np.sin((r - center) / 2)**2
            azimuth_fraction = 2 * np.arcsin(np.sqrt(np.clip(
                numerator / (np.sin(r) * math.sin(center)), 0, 1))) / math.pi
            weighted_area = trapezoid(r, 2 * math.pi * np.sin(r) * azimuth_fraction / f)
            max_weight = max(max_weight, weighted_area)
            assert weighted_area < 200 * math.pi * angle_constant**2
            comparisons += 1
    return {"response_centers": comparisons, "max_sampled_weighted_area": max_weight}


def check_integral_limits():
    max_error = 0.0
    for epsilon in (1e-3, 1e-6, 1e-10, 1e-15):
        settings = [(0, 0, 1 / epsilon)]
        for a in (0.2, 0.8):
            settings.append((a, 0, math.atan(math.sqrt(a / epsilon)) / math.sqrt(a * epsilon)))
        for b in (epsilon / 4, 0.003, 0.4):
            settings.append((0, b, math.log1p(b / epsilon) / b))
        for a, b, exact in settings:
            max_error = max(max_error, abs(alphabet_integral(epsilon, a, b) / exact - 1))

        near = alphabet_integral(epsilon, 0.5, math.sqrt(epsilon) / 2)
        far = alphabet_integral(epsilon, 0.5, 0.2)
        assert 0.4 < near * math.sqrt(epsilon) < 4
        assert 0.4 < far * 0.2 / (1 + math.log(0.2**2 / epsilon)) < 4
    assert max_error < 3e-6
    return {"explicit_endpoint_comparisons": 24, "max_relative_integral_error": max_error}


if __name__ == "__main__":
    result = {"status": "passed", "python": platform.python_version(),
              "numpy": np.__version__, "contacts": check_contacts(), "fixed_menus": check_menus(),
              "weighted_cap": check_weighted_cap(), "integral_limits": check_integral_limits(),
              "scope": "Finite geometry and endpoint diagnostics. The proofs establish the uniform law."}
    print(json.dumps(result, indent=2))
