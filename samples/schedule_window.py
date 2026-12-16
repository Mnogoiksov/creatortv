"""Original selected Scheduler methods; requires the private Slot model."""
from __future__ import annotations
from datetime import datetime, timedelta, timezone
from app.domain.models import Slot

class Scheduler:
    @staticmethod
    def _day_window(reference_time: datetime) -> tuple[datetime, datetime]:
        normalized = reference_time
        if normalized.tzinfo is None:
            normalized = normalized.replace(tzinfo=timezone.utc)
        else:
            normalized = normalized.astimezone(timezone.utc)

        day_start = normalized.replace(hour=0, minute=0, second=0, microsecond=0)
        return day_start, day_start + timedelta(days=1)

    @staticmethod
    def _clip_slot_to_window(slot: Slot, day_start: datetime, day_end: datetime) -> Slot | None:
        clipped_start = max(slot.starts_at, day_start)
        clipped_end = min(slot.ends_at, day_end)
        if clipped_end <= clipped_start:
            return None

        if clipped_start == slot.starts_at and clipped_end == slot.ends_at:
            return slot

        return slot.model_copy(
            update={
                "starts_at": clipped_start,
                "ends_at": clipped_end,
            }
        )

    def _channel_slots_for_day(
        self,
        channel_slug: str,
        day_start: datetime,
        day_end: datetime,
    ) -> list[Slot]:
        slots: list[Slot] = []

        for slot in sorted(self.slots_by_channel.get(channel_slug, []), key=lambda item: item.starts_at):
            clipped_slot = self._clip_slot_to_window(slot, day_start, day_end)
            if clipped_slot is not None:
                slots.append(clipped_slot)

        return slots
