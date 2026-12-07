from datetime import datetime, timedelta

from pydantic import BaseModel
from simnet.models.planet.self_help import PlanetSelfHelpActionLog


class ActionLogPair(BaseModel):
    start: PlanetSelfHelpActionLog
    end: PlanetSelfHelpActionLog

    @property
    def start_time(self) -> datetime:
        return self.start.time

    @property
    def end_time(self) -> datetime:
        return self.end.time

    @property
    def duration(self) -> timedelta:
        return self.end.time - self.start.time
