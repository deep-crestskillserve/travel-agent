from typing import Optional

from langchain.pydantic_v1 import BaseModel, Field
from langchain_core.tools import tool
from serpapi import GoogleSearch
from config import SERPAPI_API_KEY


class FlightsInput(BaseModel):
    departure_airport: Optional[str] = Field(
        description="Departure airport code (IATA format)"
    )
    arrival_airport: Optional[str] = Field(
        description="Arrival airport code (IATA format)"
    )
    outbound_date: Optional[str] = Field(
        description="Outbound date in format YYYY-MM-DD (e.g., 2025-08-11)"
    )
    return_date: Optional[str] = Field(
        description="Return date in format YYYY-MM-DD (e.g., 2025-08-17)"
    )
    adults: Optional[int] = Field(
        1, description="Number of adults (default: 1)"
    )
    children: Optional[int] = Field(
        0, description="Number of children (default: 0)"
    )
    infants_in_seat: Optional[int] = Field(
        0, description="Number of infants in seat (default: 0)"
    )
    infants_on_lap: Optional[int] = Field(
        0, description="Number of infants on lap (default: 0)"
    )


class FlightsInputSchema(BaseModel):
    params: FlightsInput


@tool(args_schema=FlightsInputSchema)
def flights_finder(params: FlightsInput):
    """
    Find flights using the Google Flights engine via SerpApi.

    Args:
        params (FlightsInput): Flight search criteria.

    Returns:
        dict | str: Flight search results, or an error message if search fails.
    """
    query_params = {
        "api_key": SERPAPI_API_KEY,
        "engine": "google_flights",
        "hl": "en",
        "gl": "us",
        "departure_id": params.departure_airport,
        "arrival_id": params.arrival_airport,
        "outbound_date": params.outbound_date,
        "return_date": params.return_date,
        "currency": "USD",
        "adults": params.adults,
        "children": params.children,
        "infants_in_seat": params.infants_in_seat,
        "infants_on_lap": params.infants_on_lap,
    }

    try:
        search = GoogleSearch(query_params)
        # SerpApi returns flight options under 'best_flights' or 'other_flights'
        data = search.get_dict()
        results = data.get("best_flights") or data.get("other_flights") or []
    except Exception as e:
        results = {"error": str(e)}

    return results
