import os
from utils.place_info_search import NominatimPlaceSearchTool, TavilyPlaceSearchTool
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv

class PlaceSearchTool:
    def __init__(self):
        load_dotenv()
        # Using Nominatim (FREE, no API key required) instead of Google Places
        self.nominatim_places_search = NominatimPlaceSearchTool(user_agent="AI_Trip_Planner/1.0")
        self.tavily_search = TavilyPlaceSearchTool()
        self.place_search_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the place search tool"""
        @tool
        def search_attractions(place:str) -> str:
            """Search attractions of a place using Nominatim and Tavily"""
            # Try Nominatim first (free, fast)
            nominatim_result = self.nominatim_places_search.nominatim_search_attractions(place)
            # Also get detailed info from Tavily
            tavily_result = self.tavily_search.tavily_search_attractions(place)
            return f"Attractions in {place}:\n\nNominatim Results:\n{nominatim_result}\n\nDetailed Information:\n{tavily_result}"
        
        @tool
        def search_restaurants(place:str) -> str:
            """Search restaurants of a place using Nominatim and Tavily"""
            # Try Nominatim first (free, fast)
            nominatim_result = self.nominatim_places_search.nominatim_search_restaurants(place)
            # Also get detailed info from Tavily
            tavily_result = self.tavily_search.tavily_search_restaurants(place)
            return f"Restaurants in {place}:\n\nNominatim Results:\n{nominatim_result}\n\nDetailed Information:\n{tavily_result}"
        
        @tool
        def search_activities(place:str) -> str:
            """Search activities of a place using Nominatim and Tavily"""
            # Try Nominatim first (free, fast)
            nominatim_result = self.nominatim_places_search.nominatim_search_activity(place)
            # Also get detailed info from Tavily
            tavily_result = self.tavily_search.tavily_search_activity(place)
            return f"Activities in {place}:\n\nNominatim Results:\n{nominatim_result}\n\nDetailed Information:\n{tavily_result}"
        
        @tool
        def search_transportation(place:str) -> str:
            """Search transportation of a place using Nominatim and Tavily"""
            # Try Nominatim first (free, fast)
            nominatim_result = self.nominatim_places_search.nominatim_search_transportation(place)
            # Also get detailed info from Tavily
            tavily_result = self.tavily_search.tavily_search_transportation(place)
            return f"Transportation in {place}:\n\nNominatim Results:\n{nominatim_result}\n\nDetailed Information:\n{tavily_result}"
        
        return [search_attractions, search_restaurants, search_activities, search_transportation]