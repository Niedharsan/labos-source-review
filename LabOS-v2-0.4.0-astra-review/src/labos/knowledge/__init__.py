"""Versioned scientific references for the one persistent scientist."""
from .library import KnowledgeBase, supplemental_resources


def resources(extra_dirs=()):
    from .composable import resources as composable_resources
    result = KnowledgeBase().resources() + composable_resources()
    for directory in extra_dirs:
        result.extend(supplemental_resources(directory))
    return result
