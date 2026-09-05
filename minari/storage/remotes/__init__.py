import os
from collections.abc import Callable
from typing import Dict, Optional, Type

from minari.storage.remotes.cloud_storage import CloudStorage

DEFAULT_REMOTE = "hf://farama-minari"


def get_gcps() -> type[CloudStorage]:
    from .gcp import GCPStorage

    return GCPStorage


def get_hfs() -> type[CloudStorage]:
    from .huggingface import HuggingFaceStorage

    return HuggingFaceStorage


_registry: dict[str, Callable[[], type[CloudStorage]]] = {
    "gcp": get_gcps,
    "hf": get_hfs,
}


def get_cloud_storage(
    remote_path: str | None = None, token: str | None = None
) -> CloudStorage:
    if remote_path is None:
        remote_path = os.getenv("MINARI_REMOTE", DEFAULT_REMOTE)
    cloud_type, name = remote_path.split("://", maxsplit=1)
    return _registry[cloud_type]()(name, token)
