import os
import json
import requests
import time
from typing import List, Dict, Any
from langchain_tavily import TavilySearch

class NominatimPlaceSearchTool:
    """
    OpenStreetMap Nominatim-based place search tool (FREE, no API key required).
    Uses Nominatim for place search and geocoding.
    """
    def __init__(self, user_agent: str = "AI_Trip_Planner/1.0"):
        """
        Initialize Nominatim place search tool.
        
        Args:
            user_agent: User agent string (required by Nominatim usage policy)
        """
        self.base_url = "https://nominatim.openstreetmap.org/search"
        self.user_agent = user_agent
        self.headers = {"User-Agent": user_agent}
        self.last_request_time = 0
        self.min_request_interval = 1.0  # Rate limiting: max 1 request per second
    
    def _rate_limit(self):
        """Respect Nominatim's rate limiting policy (max 1 request per second)"""
        current_time = time.time()
        time_since_last_request = current_time - self.last_request_time
        if time_since_last_request < self.min_request_interval:
            time.sleep(self.min_request_interval - time_since_last_request)
        self.last_request_time = time.time()
    
    def _search_places(self, query: str, limit: int = 10, place_type: str = None) -> List[Dict[str, Any]]:
        """
        Search for places using Nominatim API.
        
        Args:
            query: Search query string
            limit: Maximum number of results to return
            place_type: Optional POI type filter (e.g., 'tourism', 'amenity')
        
        Returns:
            List of place dictionaries with details
        """
        self._rate_limit()
        
        params = {
            "q": query,
            "format": "json",
            "limit": limit,
            "addressdetails": 1,
            "extratags": 1
        }
        
        # Add POI type filter if specified
        if place_type:
            params["q"] = f"{place_type} {query}"
        
        try:
            response = requests.get(self.base_url, params=params, headers=self.headers, timeout=10)
            response.raise_for_status()
            results = response.json()
            
            # Format results for better readability
            formatted_results = []
            for result in results[:limit]:
                formatted_result = {
                    "name": result.get("display_name", ""),
                    "type": result.get("type", ""),
                    "category": result.get("class", ""),
                    "latitude": result.get("lat", ""),
                    "longitude": result.get("lon", ""),
                    "address": result.get("address", {}),
                }
                formatted_results.append(formatted_result)
            
            return formatted_results
        except Exception as e:
            return [{"error": f"Failed to search places: {str(e)}"}]
    
    def nominatim_search_attractions(self, place: str) -> str:
        """
        Searches for attractions in the specified place using Nominatim.
        """
        query = f"tourist attractions {place}"
        results = self._search_places(query, limit=10, place_type="tourism")
        
        if results and "error" not in results[0]:
            formatted_output = f"Attractions found in {place}:\n\n"
            for idx, result in enumerate(results, 1):
                formatted_output += f"{idx}. {result['name']}\n"
                if result.get('address'):
                    addr = result['address']
                    if 'city' in addr or 'town' in addr:
                        formatted_output += f"   Location: {addr.get('city') or addr.get('town')}\n"
                formatted_output += "\n"
            return formatted_output
        else:
            return f"Could not find specific attractions for {place} using Nominatim. Try using Tavily search for more detailed information."
    
    def nominatim_search_restaurants(self, place: str) -> str:
        """
        Searches for restaurants in the specified place using Nominatim.
        """
        query = f"restaurants {place}"
        results = self._search_places(query, limit=10, place_type="amenity")
        
        if results and "error" not in results[0]:
            formatted_output = f"Restaurants found in {place}:\n\n"
            for idx, result in enumerate(results, 1):
                formatted_output += f"{idx}. {result['name']}\n"
                if result.get('address'):
                    addr = result['address']
                    if 'city' in addr or 'town' in addr:
                        formatted_output += f"   Location: {addr.get('city') or addr.get('town')}\n"
                formatted_output += "\n"
            return formatted_output
        else:
            return f"Could not find specific restaurants for {place} using Nominatim. Try using Tavily search for more detailed information."
    
    def nominatim_search_activity(self, place: str) -> str:
        """
        Searches for activities in the specified place using Nominatim.
        """
        query = f"activities {place}"
        results = self._search_places(query, limit=10)
        
        if results and "error" not in results[0]:
            formatted_output = f"Activities and places found in {place}:\n\n"
            for idx, result in enumerate(results, 1):
                formatted_output += f"{idx}. {result['name']}\n"
                if result.get('address'):
                    addr = result['address']
                    if 'city' in addr or 'town' in addr:
                        formatted_output += f"   Location: {addr.get('city') or addr.get('town')}\n"
                formatted_output += "\n"
            return formatted_output
        else:
            return f"Could not find specific activities for {place} using Nominatim. Try using Tavily search for more detailed information."
    
    def nominatim_search_transportation(self, place: str) -> str:
        """
        Searches for transportation options in the specified place using Nominatim.
        """
        # Search for various transportation-related POIs
        transport_queries = [
            f"bus station {place}",
            f"train station {place}",
            f"airport {place}",
            f"taxi {place}"
        ]
        
        all_results = []
        for query in transport_queries:
            results = self._search_places(query, limit=3)
            all_results.extend(results)
        
        if all_results and "error" not in all_results[0]:
            formatted_output = f"Transportation options found in {place}:\n\n"
            seen_names = set()
            for result in all_results:
                if result['name'] not in seen_names:
                    seen_names.add(result['name'])
                    formatted_output += f"- {result['name']}\n"
            return formatted_output
        else:
            return f"Could not find specific transportation options for {place} using Nominatim. Try using Tavily search for more detailed information."

# Keep GooglePlaceSearchTool for backward compatibility (commented out)
# class GooglePlaceSearchTool:
#     def __init__(self, api_key: str):
#         self.places_wrapper = GooglePlacesAPIWrapper(gplaces_api_key=api_key)
#         self.places_tool = GooglePlacesTool(api_wrapper=self.places_wrapper)
#     
#     def google_search_attractions(self, place: str) -> dict:
#         return self.places_tool.run(f"top attractive places in and around {place}")
#     
#     def google_search_restaurants(self, place: str) -> dict:
#         return self.places_tool.run(f"what are the top 10 restaurants and eateries in and around {place}?")
#     
#     def google_search_activity(self, place: str) -> dict:
#         return self.places_tool.run(f"Activities in and around {place}")
# 
#     def google_search_transportation(self, place: str) -> dict:
#         return self.places_tool.run(f"What are the different modes of transportations available in {place}")

class TavilyPlaceSearchTool:
    def __init__(self):
        pass

    def tavily_search_attractions(self, place: str) -> dict:
        """
        Searches for attractions in the specified place using TavilySearch.
        """
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"top attractive places in and around {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
    
    def tavily_search_restaurants(self, place: str) -> dict:
        """
        Searches for available restaurants in the specified place using TavilySearch.
        """
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"what are the top 10 restaurants and eateries in and around {place}."})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
    
    def tavily_search_activity(self, place: str) -> dict:
        """
        Searches for popular activities in the specified place using TavilySearch.
        """
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"activities in and around {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result

    def tavily_search_transportation(self, place: str) -> dict:
        """
        Searches for available modes of transportation in the specified place using TavilySearch.
        """
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"What are the different modes of transportations available in {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
    
