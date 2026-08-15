"""Placeholder state schema for the standalone dashboard backend."""

from dataclasses import asdict, dataclass, field
from typing import Optional


@dataclass
class SafarState:
    timestamp: float = 0.0
    hazard: bool = False
    risk: str = "SAFE"
    decision: str = "CONTINUE"
    lead: dict = field(default_factory=lambda: {
        "track_id": None, "class_name": None, "path_relevance": None,
        "traffic_state": None, "apparent_motion": None,
    })
    distance_m: Optional[float] = None
    ego_speed_kmh: Optional[float] = None
    closing_speed_kmh: Optional[float] = None
    ttc_seconds: Optional[float] = None
    reason: str = "Placeholder state: SAFAR core is not connected."
    tracks: list = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)
