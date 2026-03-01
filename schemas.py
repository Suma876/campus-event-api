from pydantic import BaseModel

class Event(BaseModel):
    id: int
    title: str
    description: str
    location: str


class RSVP(BaseModel):
    event_id: int
    student_name: str