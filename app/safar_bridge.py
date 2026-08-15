"""Replaceable future bridge to the SAFAR core."""

import time

from .state import SafarState


class SafarBridge:
    """Provides a safe placeholder state without importing SAFAR core."""

    connected = False

    def get_state(self) -> dict:
        state = SafarState(timestamp=time.time())
        return state.to_dict()
