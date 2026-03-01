from fastapi import FastAPI
from typing import List

app = FastAPI()

events = []
rsvps = []


@app.get("/")
def home():
    return {"message": "Campus Event API"}


@app.get("/events")
def get_events():
    return events


@app.post("/events")
def create_events(new_events: List[dict]):
    events.extend(new_events)
    return {"message": "Events added successfully", "events": new_events}


@app.post("/rsvp")
def rsvp_event(data: dict):
    rsvps.append(data)
    return {"message": "RSVP successful", "data": data}


@app.get("/rsvp")
def get_rsvp():
    return rsvps