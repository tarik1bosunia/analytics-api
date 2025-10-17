from fastapi import APIRouter
from .schema import (EventSchema, EventListSchema, EventCreateSchema, EventUpdateSchema)
router = APIRouter()
from api.db.config import DATABASE_URL
# GET /api/events
@router.get("/")
def read_events() -> EventListSchema:
    print("DATABASE_URL: ", DATABASE_URL)
    return EventListSchema(results=[
        EventSchema(id=10),
        EventSchema(id=12),
        EventSchema(id=9),
    ], count=3)


# POST /api/events
@router.post("/")
def create_event(payload:EventCreateSchema) -> EventSchema:
    data = payload.model_dump() # payload: dict -> pydantic
    return EventSchema(id=123, **data)

# GET /api/evnets/23
@router.get("/{event_id}")
def get_event(event_id: int) -> EventSchema:
    return EventSchema(id=event_id)


# PUT /api/evnets/23
@router.put("/{event_id}")
def update_event(event_id: int, payload:EventUpdateSchema) -> EventSchema:
    data = payload.model_dump() # payload: dict -> pydantic
    return EventSchema(id=event_id, **data)


# DELETE /api/evnets/23
@router.delete("/{event_id}")
def delete_event(event_id: int) -> EventSchema:
    return EventSchema(id=event_id)


