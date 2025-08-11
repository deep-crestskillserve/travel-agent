from typing import Optional

from langchain.pydantic_v1 import BaseModel, Field
from langchain_core.tools import tool
from serpapi import GoogleSearch
from config import SERPAPI_API_KEY


class HotelsInput(BaseModel):
    q: str = Field(
        description="Hotel location (city, region, or specific landmark)"
    )
    check_in_date: str = Field(
        description="Check-in date in format YYYY-MM-DD (e.g., 2025-08-11)"
    )
    check_out_date: str = Field(
        description="Check-out date in format YYYY-MM-DD (e.g., 2025-08-18)"
    )
    adults: Optional[int] = Field(
        1, description="Number of adult guests (default: 1)"
    )
    children: Optional[int] = Field(
        0, description="Number of child guests (default: 0)"
    )
    sort_by: Optional[str] = Field(
        None,
        description=(
            "Sort order for results. Examples: 'relevance', 'lowest_price', "
            "'highest_rating', 'most_reviewed', 'hotel_class'."
        ),
    )
    rooms: Optional[int] = Field(
        1, description="Number of rooms required (default: 1)"
    )
    hotel_class: Optional[str] = Field(
        None, description="Filter by hotel star rating (comma-separated values, e.g., '2,3,4')"
    )


class HotelsInputSchema(BaseModel):
    params: HotelsInput


@tool(args_schema=HotelsInputSchema)
def hotels_finder(params: HotelsInput):
    '''
    Find hotels using the Google Hotels engine.

    Returns:
        dict: Hotel search results.
    '''

    query_params = {
        'api_key': SERPAPI_API_KEY,
        'engine': 'google_hotels',
        'hl': 'en',
        'gl': 'us',
        'q': params.q,
        'check_in_date': params.check_in_date,
        'check_out_date': params.check_out_date,
        'currency': 'USD',
        'adults': params.adults,
        'children': params.children,
        'sort_by': params.sort_by,
        'rooms': params.rooms,
        'hotel_class': params.hotel_class,
    }

    try:
        search = GoogleSearch(query_params)
        results = search.get_dict().get("properties", [])
    except Exception as e:
        results = {"error": str(e)}

    return results
