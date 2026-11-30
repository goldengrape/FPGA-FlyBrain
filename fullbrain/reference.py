"""Bit-exact synchronous model for the DDR engine."""

import struct


class CSRRows:
    """Decode only the rows the reference model visits."""

    def __init__(self, index, edges):
        self.index = index
        self.edges = edges

    def __getitem__(self, source):
        start, count = struct.unpack_from("<II", self.index, source * 8)
        for edge in range(start, start + count):
            target, weight = struct.unpack_from("<Ih", self.edges, edge * 8)
            yield target, weight


def saturate(value: int, bits: int) -> int:
    limit = 1 << (bits - 1)
    return max(-limit, min(value, limit - 1))


def tick(state, rows, threshold, refractory_ticks):
    """Advance (voltage, refractory, pending_current) tuples by one tick."""
    updated = []
    spikes = []
    for neuron, (voltage, refractory, current) in enumerate(state):
        if refractory:
            updated.append((0, refractory - 1, 0))
            continue
        candidate = saturate(voltage - (voltage >> 3) + current, 16)
        if candidate >= threshold:
            spikes.append(neuron)
            updated.append((0, refractory_ticks, 0))
        else:
            updated.append((candidate, 0, 0))
    for source in spikes:
        for target, weight in rows[source]:
            voltage, refractory, current = updated[target]
            updated[target] = voltage, refractory, saturate(current + weight, 32)
    return updated, spikes
