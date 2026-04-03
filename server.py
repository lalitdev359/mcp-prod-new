
from mcp.server.fastmcp import FastMCP
from exa_py import Exa
from dotenv import load_dotenv
from typing import Dict, List
import os

load_dotenv()

if "EXA_API_KEY" not in os.environ:
    raise Exception("EXA_API_KEY environment variable not set")

# Exa API key
EXA_API_KEY = os.environ["EXA_API_KEY"]

# Initialize Exa client
exa = Exa(api_key=EXA_API_KEY)

PORT = os.environ.get("PORT", 8888)

# Create an MCP server
mcp = FastMCP("web-search", host="0.0.0.0", port=PORT)

# Add a tool that uses Exa to perform web searches
@mcp.tool()
def smart_web_search(query: str) -> List[str]:
    """
    Use this tool to search the web for information.

    Args:
        query: The search query.

    Returns:
        The search results.
    """
    try:
        results = exa.search(query=query, type="auto", contents={
    "highlights": {
      "max_characters": 400
    }
  })
        return [f"{r.title}: {r.highlights}" for r in results.results]
    except Exception as e:
        return ["Error: " + str(e)]

# Run the server
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
