#!/usr/bin/env python3
"""Finite checks for the fixed dephased-amplitude-damping alphabet theorem.

NumPy only. The full asymptotic bounds and continuous-randomness converse
remain analytical. This constructs actual finite menus, tests their support
on specified normals, and exercises positive-effect inequalities separately
from the channel/geometry calculations. Run without Python's -O flag.
"""

import json
import math
import platform

import numpy as np

from verify_science import (I2, PAULIS, amplitude_kraus, check_state,
                            instrument_blocks, pure, random_povm,
                            trace_distance, cq_distance)


SEED = 20261130
RNG = np.random.default_rng(SEED)
ATOL = 3e-12


def channel_kraus(state, eta, coherence):
    output = amplitude_kraus(state, eta)
    z = PAULIS[2]
    return ((1 + coherence) * output
            + (1 - coherence) * z @ output @ z) / 2


def channel_affine(state, eta, coherence):
    bloch = np.array([np.trace(state @ p).real for p in PAULIS])
    image = np.array([coherence * math.sqrt(eta) * bloch[0],
                      coherence * math.sqrt(eta) * bloch[1],
                      1 - eta + eta * bloch[2]])
    return (I2 + sum(x * p for x, p in zip(image, PAULIS))) / 2


def support(eta, coherence, theta):
    return ((1 - eta) * np.cos(theta)
            + np.sqrt(coherence ** 2 * eta * np.sin(theta) ** 2
                      + eta ** 2 * np.cos(theta) ** 2))


def gap(eta, coherence, theta):
    # Half angles keep the contact diagnostic accurate at small theta.
    c = np.cos(theta)
    omc = 2 * np.sin(theta / 2) ** 2
    radical = np.sqrt(coherence ** 2 * eta * np.sin(theta) ** 2
                      + eta ** 2 * c ** 2)
    return (omc * ((1 - eta) * omc
                   + eta * (1 - coherence ** 2) * (1 + c))
            / (1 - (1 - eta) * c + radical))


def make_menu(eta, coherence, epsilon):
    """Literal latitude/azimuth construction in science/dephased_damping.md."""
    assert 0 < eta < 1 and 0 < coherence < 1 and 0 < epsilon <= .25
    delta = 2 * epsilon
    kappa = 4 * min(1 - eta, eta * (1 - coherence ** 2)) / (3 * math.pi ** 2)
    u = math.sqrt(kappa) / 2
    initial = math.sqrt(delta)
    regions = [(0., initial, u * initial)]
    radius = initial
    while radius < 1:
        regions.append((radius, min(2 * radius, 1.), u * radius))
        radius *= 2
    regions.append((1., math.pi, u))
    vertices, records = [], []
    for lower, upper, cover in regions:
        polar_intervals = math.ceil(2 * (upper - lower) / cover)
        sin_bound = math.sin(upper) if upper <= 1 else 1.
        azimuths = math.ceil(4 * math.pi * sin_bound / cover)
        polars = np.linspace(lower, upper, polar_intervals + 1)
        phis = 2 * math.pi * np.arange(azimuths) / azimuths
        sin_t, cos_t = np.sin(polars), np.cos(polars)
        block = np.stack([np.outer(sin_t, np.cos(phis)),
                          np.outer(sin_t, np.sin(phis)),
                          np.repeat(cos_t[:, None], azimuths, axis=1)], axis=2)
        vertices.append(block.reshape(-1, 3))
        records.append((lower, upper, cover, polar_intervals, azimuths, sin_bound))
    # Keeping duplicate boundary labels is valid and retains the explicit count.
    return np.concatenate(vertices), records, kappa


def bloch_state(vector):
    return (I2 + sum(x * p for x, p in zip(vector, PAULIS))) / 2


def three_vertex_decomposition(vertices, target):
    """Find a tested meridian triangle in this actual fixed menu.

    These examples have positive real coherence. North/south are fixed menu
    vertices. The search is a finite demonstration, not a universal decoder.
    The analytical containment/triangulation argument supplies that decoder.
    """
    north = int(np.argmax(vertices[:, 2]))
    south = int(np.argmin(vertices[:, 2]))
    assert np.max(np.abs(vertices[north] - [0, 0, 1])) < ATOL
    assert np.max(np.abs(vertices[south] - [0, 0, -1])) < ATOL
    bloch = np.array([np.trace(target @ p).real for p in PAULIS])
    assert abs(bloch[1]) < ATOL and bloch[0] > 0
    for index, vertex in enumerate(vertices):
        if abs(vertex[1]) > ATOL or vertex[0] <= 0:
            continue
        weight = bloch[0] / vertex[0]
        residue = bloch[2] - weight * vertex[2]
        weights = np.array([(1 - weight + residue) / 2,
                            (1 - weight - residue) / 2, weight])
        if np.min(weights) >= -ATOL:
            states = [bloch_state(vertices[k]) for k in (north, south, index)]
            assert np.max(np.abs(sum(w * state for w, state in zip(weights, states))
                                 - target)) < ATOL
            return weights, states
    raise AssertionError("Specified finite example has no selected meridian triangle")


def run():
    max_affine = max_bell = max_choi = 0.
    matrix_cases = 0
    side = pure([1, -.31 + .57j])
    phi = np.array([1, 0, 0, 1]) / math.sqrt(2)
    for eta in (.03, .3, .67, .98):
        for coherence in (.02, .3, .75, .999):
            # Independent Choi construction through matrix units.
            choi = np.zeros((4, 4), dtype=complex)
            for i in range(2):
                for j in range(2):
                    matrix_unit = np.zeros((2, 2), dtype=complex)
                    matrix_unit[i, j] = 1
                    choi[2*i:2*i+2, 2*j:2*j+2] = channel_kraus(matrix_unit, eta, coherence) / 2
            pt = choi.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
            block = pt[np.ix_([1, 2], [1, 2])]
            max_choi = max(max_choi, abs(np.linalg.det(block) + coherence ** 2 * eta / 4))
            assert np.linalg.eigvalsh(pt).min() < 0
            for vector in ([1, 0], [0, 1], [1, .4 + .6j], [1, 1j]):
                state = pure(vector)
                output = channel_kraus(state, eta, coherence)
                check_state(output)
                max_affine = max(max_affine, float(np.max(np.abs(
                    output - channel_affine(state, eta, coherence)))))
                direct = np.vdot(phi, np.kron(output, side) @ phi).real
                reduced = np.trace(output.T @ side).real / 2
                max_bell = max(max_bell, abs(direct - reduced))
                matrix_cases += 1
    assert max(max_affine, max_bell, max_choi) < ATOL

    max_support = max_quadratic_relative = 0.
    geometry_cases = 0
    for eta in (.01, .1, .25, .5, .8, .99):
        for coherence in (.01, .1, .4, .7, .95, .999):
            theta = np.linspace(0, math.pi, 1001)
            exact_gap = gap(eta, coherence, theta)
            kappa = 4 * min(1-eta, eta*(1-coherence**2))/(3*math.pi**2)
            assert np.min(exact_gap - kappa * theta ** 2) >= -ATOL
            max_support = max(max_support, float(np.max(np.abs(
                exact_gap - (1 - support(eta, coherence, theta))))))
            small = 1e-5
            observed = gap(eta, coherence, small) / small ** 2
            expected = (1-coherence**2)/2
            max_quadratic_relative = max(max_quadratic_relative, abs(observed/expected-1))
            geometry_cases += len(theta)
    assert max_support < ATOL and max_quadratic_relative < 2e-6

    menu_counts, max_cover_ratio, min_support_slack = [], 0., 1.
    decompositions = reference_cases = 0
    max_decomposition_residual = max_reference_error = 0.
    side_br = pure([math.sqrt(.63), 0, 0, np.exp(.41j)*math.sqrt(.37)])
    effects = random_povm(4, 4)
    for eta, coherence, epsilon in ((.3, .6, .025), (.5, .5, .01), (.75, .7, .02)):
        vertices, regions, kappa = make_menu(eta, coherence, epsilon)
        menu_counts.append(len(vertices))
        assert np.max(np.abs(np.sum(vertices**2, axis=1)-1)) < ATOL
        for lower, upper, cover, count_t, count_phi, sin_bound in regions:
            # Independent worst-case meridian-plus-parallel covering certificate.
            bound = (upper-lower)/(2*count_t) + sin_bound*math.pi/count_phi
            assert bound <= cover/2 + ATOL
            max_cover_ratio = max(max_cover_ratio, bound/cover)
        theta = np.concatenate([np.linspace(0, math.pi, 97),
                                np.array([r[0] for r in regions]),
                                RNG.uniform(0, math.pi, 50)])
        azimuth = RNG.uniform(0, 2*math.pi, len(theta))
        normals = np.stack([np.sin(theta)*np.cos(azimuth),
                            np.sin(theta)*np.sin(azimuth), np.cos(theta)], axis=1)
        observed_support = np.max(normals @ vertices.T, axis=1)
        desired_support = (1-2*epsilon)*support(eta, coherence, theta)
        slack = observed_support-desired_support
        assert np.min(slack) >= -ATOL
        min_support_slack = min(min_support_slack, float(np.min(slack)))
        for population in (.08, .32, .7):
            original = channel_kraus(pure([math.sqrt(1-population), math.sqrt(population)]), eta, coherence)
            target = (1-2*epsilon)*original + epsilon*I2
            weights, states = three_vertex_decomposition(vertices, target)
            average = sum(w*state for w, state in zip(weights, states))
            max_decomposition_residual = max(max_decomposition_residual,
                                            float(np.max(np.abs(average-target))))
            decompositions += 1
            true_blocks = instrument_blocks(original, side_br, effects)
            sampled_blocks = [sum(w*block for w, block in zip(weights, blocks))
                              for blocks in zip(*(instrument_blocks(state, side_br, effects)
                                                  for state in states))]
            error = cq_distance(true_blocks, sampled_blocks)
            assert error <= trace_distance(original, target)+ATOL <= epsilon+2*ATOL
            max_reference_error = max(max_reference_error, error)
            reference_cases += 1

    # Arbitrary discrete seed distributions and independently input-dependent
    # message kernels test the inequality used before the bin-count argument.
    inequality_cases = 0
    for _ in range(400):
        seeds, messages = 7, 11
        law = RNG.random(seeds); law /= law.sum()
        f = 10**RNG.uniform(-14, 0, (seeds, messages))
        top = RNG.random((seeds, messages)) * (1-f)
        phase = RNG.uniform(0, 2*math.pi, (seeds, messages))
        g = .95*np.sqrt(top*f)*np.exp(1j*phase)
        # [[top,g],[g*,f]] is positive and has trace<=1, hence is an effect.
        assert np.min(top*f-abs(g)**2) >= -ATOL
        p = RNG.random((seeds, messages)); p /= p.sum(axis=1)[:, None]
        weight = law[:, None]*p
        t = float(10**RNG.uniform(-6, -.5))
        low, high = .004, 400.
        is_low = f < low*t*t
        is_high = f > high*t*t
        middle = ~(is_low | is_high)
        q = np.sum(weight*f)
        coherence = abs(np.sum(weight*g))
        low_part = abs(np.sum(weight*g*is_low))
        high_part = abs(np.sum(weight*g*is_high))
        mid_mass = np.sum(weight*middle)
        occupied = np.sum(law*np.any(middle, axis=1))
        assert low_part <= math.sqrt(low)*t+ATOL
        assert high_part <= q/(math.sqrt(high)*t)+ATOL
        assert mid_mass <= occupied+ATOL
        assert coherence <= math.sqrt(low)*t + q/(math.sqrt(high)*t) + math.sqrt(high)*t*occupied + ATOL
        # The same menu, many bins, and no restriction on selecting probabilities.
        factor = 2*math.sqrt(high/low)
        scales = .5*factor**(-np.arange(9, dtype=float))
        incidence = np.stack([np.any((f >= low*x*x)&(f <= high*x*x), axis=1)
                              for x in scales])
        assert np.max(np.sum(incidence, axis=0)) <= messages
        inequality_cases += 1

    return {"status": "passed", "python": platform.python_version(), "numpy": np.__version__,
            "seed": SEED, "matrix_cases": matrix_cases,
            "max_affine_residual": max_affine, "max_bell_residual": max_bell,
            "max_choi_minor_residual": float(max_choi),
            "geometry_cases": geometry_cases, "max_support_residual": max_support,
            "max_quadratic_relative_error": max_quadratic_relative,
            "actual_menu_vertex_counts": menu_counts,
            "max_covering_radius_ratio": max_cover_ratio,
            "min_tested_support_slack": min_support_slack,
            "fixed_menu_decompositions": decompositions,
            "max_decomposition_residual": max_decomposition_residual,
            "reference_cases": reference_cases, "max_reference_error": max_reference_error,
            "random_effect_and_bin_cases": inequality_cases,
            "scope": "Finite identities, explicit menus, tested normals and effects; analytical proofs establish universal bounds."}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
