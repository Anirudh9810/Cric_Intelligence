import os
import sys
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from logger_utils import log_event

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    log_event("WARNING: GEMINI_API_KEY not found in environment")

# Define the server script path
SERVER_SCRIPT = os.path.join(os.path.dirname(os.path.realpath(__file__)), "mcp_server.py")

async def ask_agent(prompt: str, model_name: str = "gemini-2.5-flash") -> str:
    """Connects to MCP server, calls Gemini with tools, and executes them."""
    log_event("MCP Client is calling server...")
    
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[SERVER_SCRIPT]
    )

    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                log_event("Server connected.")
                
                # Get available tools from MCP server
                tools_result = await session.list_tools()
                
                # Convert MCP tools to Gemini function declarations
                gemini_tools = []
                mcp_tool_map = {}
                for t in tools_result.tools:
                    mcp_tool_map[t.name] = t
                    
                    # Basic conversion - assuming parameters are dicts 
                    gemini_tools.append(
                        types.Tool(
                            function_declarations=[
                                types.FunctionDeclaration(
                                    name=t.name,
                                    description=t.description,
                                    parameters=t.inputSchema
                                )
                            ]
                        )
                    )

                # Initialize Gemini client
                client = genai.Client(api_key=API_KEY)
                
                log_event(f"Throttling: Waiting 15 seconds before calling LLM ({model_name})...")
                time.sleep(15)
                
                # Note: Google Search Grounding cannot be combined with Function Calling in the Gemini API.
                # So we must rely on our MCP server's search_web tool.
                
                # First pass: Ask Gemini with tools
                config = types.GenerateContentConfig(
                    tools=gemini_tools,
                    temperature=0.0,
                    system_instruction="You are Cric Intelligence, a cricket stats AI. The current year is 2026. You MUST use 'search_web' to find Cricbuzz URLs for stats, and then use 'deep_scrape_url' to read the tables on those URLs before answering. NEVER rely on internal training data for recent events."
                )
                
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=config
                )

                # Check if Gemini wants to call a function
                if response.function_calls:
                    results = []
                    for function_call in response.function_calls:
                        tool_name = function_call.name
                        tool_args = function_call.args
                        
                        log_event(f"Agent requested tool: {tool_name} with args {tool_args}")
                        
                        # Call MCP Server Tool
                        tool_result = await session.call_tool(tool_name, arguments=tool_args)
                        
                        # Assuming tool_result.content is a list of TextContent objects
                        result_text = "\n".join([c.text for c in tool_result.content if c.type == "text"])
                        results.append(types.Part.from_function_response(
                            name=tool_name,
                            response={"result": result_text}
                        ))
                    
                    log_event(f"Throttling: Waiting 15 seconds before final LLM call ({model_name})...")
                    time.sleep(15)
                    
                    # Second pass: Give Gemini the tool results
                    final_prompt = [prompt, response.candidates[0].content] + results
                    final_response = client.models.generate_content(
                        model=model_name,
                        contents=final_prompt
                    )
                    return final_response.text
                
                # If no function call, just return text
                return response.text

    except Exception as e:
        log_event(f"Error in ask_agent: {e}")
        return f"Agent Error: {e}"
