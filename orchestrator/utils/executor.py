from orchestrator.services.math_service import solve
from orchestrator.services.weather_service import get_weather
from orchestrator.services.knowledge_service import get_answer

def execute_steps(steps):
    results = []

    for step in steps:
        tool = step["tool"]
        inp = step["input"]

        if tool == "math":
            result = solve(inp)
        elif tool == "weather":
            result = get_weather(inp)
        elif tool == "knowledge":
            result = get_answer(inp)
        else:
            result = "Unknown tool"

        results.append({
            "tool": tool,
            "result": result
        })

    return results