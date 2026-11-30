from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import random

@dataclass
class Slot:
    slot_id: int
    occupied: bool = False
    sensor: str = "ultrasonic"
    updated_at: str = ""

class ParkingLot:
    """In-memory parking model; sensor readings can come from hardware or simulation."""
    def __init__(self, slot_count=8):
        if slot_count < 1:
            raise ValueError("slot_count must be positive")
        self.slots = [Slot(i + 1, False, updated_at=self._now()) for i in range(slot_count)]

    @staticmethod
    def _now():
        return datetime.now(timezone.utc).isoformat()

    def snapshot(self):
        return [asdict(s) for s in self.slots]

    def update_slot(self, slot_id, occupied):
        if slot_id < 1 or slot_id > len(self.slots):
            raise IndexError("slot_id is outside the configured parking lot")
        slot = self.slots[slot_id - 1]
        slot.occupied = occupied
        slot.updated_at = self._now()
        return asdict(slot)

    def simulate(self):
        for slot in self.slots:
            self.update_slot(slot.slot_id, random.random() < 0.45)
        return {"slots": self.snapshot(), "available": self.available_count}

    @property
    def available_count(self):
        return sum(not s.occupied for s in self.slots)
