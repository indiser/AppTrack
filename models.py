from dataclasses import dataclass
from typing import Optional
from datetime import date

@dataclass
class Application:
    id: Optional[int]
    title: str
    org: str
    type: str  # job, internship, hackathon, competition, grant
    platform: str
    url: str
    deadline: Optional[date]
    status: str  # pending, applied, interview, offer, rejected
    date_applied: Optional[date]
    notes: str
    contact_used: str = ''

    @property
    def days_until_deadline(self) -> Optional[int]:
        """Returns the number of days until the deadline, or None if no deadline."""
        if not self.deadline:
            return None
        return (self.deadline - date.today()).days
