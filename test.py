from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

# response = tavily_search("best hotels in Ella - Sri Lanka")
# print(response)

flights = search_flights("Plan a 7 days Sri Lanka trip from Bangladesh")
print(flights)