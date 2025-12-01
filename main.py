"""
AI Coding Agent - Main Entry Point

An AI-powered coding assistant that uses Google's Gemini AI to help with various
code-related tasks including code analysis, debugging, feature implementation,
and automated testing.

Usage:
    uv run main.py "Your question or task"
    uv run main.py "Your question or task" --verbose

The agent has access to tools for:
- Listing files and directories
- Reading file contents
- Writing to files
- Executing Python files
"""

import os
from dotenv import load_dotenv
from google import genai
import sys
from google.genai import types
from functions.get_files_info import get_files_info_tool
from functions.get_file_content import get_file_content_tool
from functions.write_file import write_file_tool
from functions.run_python_file import run_python_file_tool
from execute_function import execute_function
from config import SYSTEM_PROMPT


def main():
    """
    Main function for the AI coding agent.
    
    Initializes the Gemini AI client, processes user queries, and manages
    the conversation flow with tool calling capabilities.
    """
    # Load environment variables from .env file
    load_dotenv()

    # Get the Gemini API key from environment variables
    api_key = os.getenv("GEMINI_API_KEY")

    # Initialize the Gemini AI client
    client = genai.Client(api_key=api_key)

    # System prompt that defines the agent's behavior and capabilities
    system_prompt = SYSTEM_PROMPT
    # Check if a prompt was provided as command-line argument
    if len(sys.argv) < 2:
        print("Please provide a prompt as a command-line argument.")
        sys.exit(1)

    # Check for verbose flag to enable detailed output
    verbose_flag = False
    
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose_flag = True
    
    # Get the user's prompt from command-line arguments
    prompt = sys.argv[1]

    # Initialize the conversation with the user's prompt
    messages = [
        types.Content(role="user",
        parts=[types.Part(text=prompt)])
    ]

    # Define the available tools for the AI agent
    available_functions = types.Tool(function_declarations = [get_files_info_tool, 
                                                              get_file_content_tool, 
                                                              write_file_tool, 
                                                              run_python_file_tool
                                                             ])

    # Configure the content generation with tools and system instructions
    config = types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)

    # Maximum number of iterations to prevent infinite loops
    max_iters = 20

    # Main agent loop - iterate until task is complete or max iterations reached
    for iteration in range(0, max_iters):
        # Generate a response from the AI model
        response = client.models.generate_content(
            model = "gemini-2.0-flash-001",
            contents = messages,
            config = config
        )

        # Check if response contains usage metadata
        if response is None or response.usage_metadata is None:
            print("No usage metadata available.")
            return
        
        # Print token usage information if verbose flag is set
        if verbose_flag:
            print(f"User prompt: {prompt}")
            print(f"Prompt Tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response Tokens: {response.usage_metadata.candidates_token_count}")

        # Add the model's response to the conversation history
        if response.candidates:
            for candidate in response.candidates:
                if candidate is None or candidate.content is None:
                    continue
                messages.append(candidate.content)

        # Handle function calls if the model requests to use tools
        if response.function_calls:
            for function_call in response.function_calls:
                # Execute the requested function and get the result
                function_response = execute_function(function_call, verbose=verbose_flag)
                print(function_response)
                # Add the function response to conversation history
                messages.append(function_response)
        else:
            # No more function calls - print the final response and exit
            print(response.text)
            return
   
    

if __name__ == "__main__":
    main()
