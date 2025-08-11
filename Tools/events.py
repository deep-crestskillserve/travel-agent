from typing import Optional

from langchain.pydantic_v1 import BaseModel, Field
from langchain_core.tools import tool
from serpapi import GoogleSearch
from config import SERPAPI_API_KEY


class EventsInput(BaseModel):
    q: str = Field(
        description="Search query for the event (e.g., 'music concerts', 'tech conferences')"
    )
    location: Optional[str] = Field(
        None, description="City or location where the event is happening (e.g., 'New York', 'Los Angeles')"
    )
    hl: Optional[str] = Field(
        "en", description="Language code for the results (default: 'en')"
    )
    gl: Optional[str] = Field(
        "us", description="Country code for the results (default: 'us')"
    )
    date: Optional[str] = Field(
        None, description="Event date filter. Possible values: 'today', 'tomorrow', 'weekend', 'next_week', or date range 'YYYY-MM-DD..YYYY-MM-DD'"
    )


class EventsInputSchema(BaseModel):
    params: EventsInput


@tool(args_schema=EventsInputSchema)
def events_finder(params: EventsInput):
    """
    Find events using the Google Events engine via SerpApi.

    Args:
        params (EventsInput): Event search criteria.

    Returns:
        dict | str: Event search results, or an error message if search fails.
    """
    query_params = {
        "api_key": SERPAPI_API_KEY,
        "engine": "google_events",
        "q": params.q,
        "hl": params.hl,
        "gl": params.gl,
        "location": params.location,
        "date": params.date,
    }

    try:
        search = GoogleSearch(query_params)
        results = search.get_dict().get("events_results", [])
    except Exception as e:
        results = {"error": str(e)}

    return results
