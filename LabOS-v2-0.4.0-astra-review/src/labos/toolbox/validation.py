"""Reject unsupported exact inputs; never repair, clamp, or redesign them."""
import math

IUPAC = frozenset("ACGTRYSWKMBDHVN")


def dna(sequence, *, ambiguous=False, allow_empty=False, label="sequence"):
    alphabet = IUPAC if ambiguous else frozenset("ACGT")
    if not isinstance(sequence, str) or (not sequence and not allow_empty):
        raise ValueError(f"{label} must be nonempty exact DNA text")
    if any(c not in alphabet for c in sequence):
        raise ValueError(f"{label} must contain only uppercase {'IUPAC DNA' if ambiguous else 'ACGT'}; no characters were removed or changed")
    if len(sequence) > 2_000_000:
        raise ValueError(f"{label} exceeds the 2,000,000 bp execution budget; input was not truncated")
    return sequence


def integer(value, label, low=None, high=None):
    if type(value) is not int or (low is not None and value < low) or (high is not None and value > high):
        raise ValueError(f"{label} must be an integer in [{low}, {high}]; value was not clamped")
    return value


def number(value, label, low=None, high=None):
    if type(value) not in (int, float) or not math.isfinite(value) or (low is not None and value < low) or (high is not None and value > high):
        raise ValueError(f"{label} is outside supported numeric bounds; value was not changed")
    return value


def topology(value):
    if value not in ("linear", "circular"):
        raise ValueError("topology must be exactly linear or circular")
    return value


def boolean(value, label):
    if type(value) is not bool:
        raise ValueError(f"{label} must be a boolean")
    return value
