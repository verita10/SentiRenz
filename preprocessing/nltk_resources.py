"""
Helpers for locating bundled NLTK data in offline/PyInstaller builds.
"""

import os
from typing import List

import nltk

from utils.resource_path import resource_path


def configure_nltk_data_path() -> List[str]:
    """
    Add project-local or PyInstaller-bundled nltk_data directories to NLTK.

    Returns:
        List[str]: Existing paths that were added or already available.
    """
    candidates = []

    candidates.append(resource_path('nltk_data'))

    configured_paths = []
    for candidate in candidates:
        if not candidate.exists():
            continue

        path_str = str(candidate)
        configured_paths.append(path_str)

        if path_str not in nltk.data.path:
            nltk.data.path.insert(0, path_str)

    if configured_paths:
        existing_env = os.environ.get('NLTK_DATA', '')
        env_paths = [path for path in existing_env.split(os.pathsep) if path]

        for path_str in reversed(configured_paths):
            if path_str not in env_paths:
                env_paths.insert(0, path_str)

        os.environ['NLTK_DATA'] = os.pathsep.join(env_paths)

    return configured_paths
