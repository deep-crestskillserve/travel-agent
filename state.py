from typing import TypedDict, Annotated, List
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages

class PlannerState(TypedDict):
    messages: Annotated[List[AnyMessage], add_messages]
    destination: str
    budget: float
    dates: List[str]
    interests: List[str]
    flight_data: dict
    weather_data: dict
    event_data: List[dict]
    itinerary: str
    feedback: str