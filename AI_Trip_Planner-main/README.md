
Problem Statement
The AI Trip Planner is an intelligent agentic application designed to generate detailed travel itineraries. It solves the problem of manual trip planning by leveraging Large Language Models (LLMs) and real-time tools to research destinations, find attractions/restaurants, check weather, and calculate expenses, providing a comprehensive travel plan based on user queries.

2. Code Flow & Outline
The application follows a Client-Server architecture with an Agentic Workflow:

User Input (Frontend):
The user interacts with a Streamlit interface (streamlit_app.py).
They enter a query like "Plan a 5-day trip to Paris".
The app sends a POST request to the backend API (http://localhost:8000/query).
API Handling (Backend):
FastAPI (main.py) receives the request.
It initializes the GraphBuilder from agent/agentic_workflow.py.
The GraphBuilder constructs a LangGraph state graph.
Agentic Workflow (Core Logic):
The graph starts at the agent node.
The LLM (Groq, OpenAI, or Google) analyzes the query and decides if it needs tools.
Tool Execution:
If tools are needed (e.g., to find hotels or weather), the flow moves to the tools node.
Tools like PlaceSearchTool, WeatherInfoTool, etc., are executed.
Loop: The results are fed back to the agent, which may call more tools or generate the final answer.
Once satisfied, the agent produces the final itinerary.
Response & Visualization:
The backend returns the generated plan to Streamlit.
It also saves a visualization of the agent's decision graph (my_graph.png).
Streamlit displays the formatted itinerary to the user.



Techncal outlne:

Frontend: Streamlit (Python-based UI).
Backend: FastAPI (High-performance web framework).
Orchestration: LangGraph (Stateful multi-agent workflow).
LLM Integration: LangChain (Interfaces with Groq, OpenAI, Google).
Tools:
Search: Google Places API & Tavily API (utils/place_info_search.py).
Weather: Custom tool (tools/weather_info_tool.py).
Utilities: Calculator, Currency Converter.

```uv --version
```


```import shutil
print(shutil.which("uv"))```

```pip install uv```

```uv init AI_Travel_Planner```

```uv pip list```

```uv python list```

```uv python install ypy-3.10.16-windows-x86_64-none```

```uv python list```

```uv venv env --python cpython-3.10.18-windows-x86_64-none```

```uv add pandas```

#if you have conda then first deactivate that
```conda deactivate```

```uv venv env --python cpython-3.10.18-windows-x86_64-none```

## use this command from your virtual env
```C:\Users\sunny\AI_Trip_Planner\env\Scripts\activate.bat```


```
streamlit run streamlit_app.py
```

```
uvicorn main:app --reload --port 8000
```