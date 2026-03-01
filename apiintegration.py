from fastapi import APIRouter
from schemas import Event, RSVP

router = APIRouter()

events = []
rsvps = []


@router.post("/events")
def create_events(new_events: list[Event]):
    events.extend(new_events)
    return {"message": "Events added successfully", "events": events}


@router.get("/events")
def get_events():
    return events


@router.post("/rsvp")
def rsvp_event(rsvp: RSVP):
    rsvps.append(rsvp)
    return {"message": "RSVP successful", "data": rsvp}


@router.get("/rsvp")
def get_rsvps():
    return rsvps 