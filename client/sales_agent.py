import os
import asyncio
from google import genai
from fastmcp import Client
from dotenv import load_dotenv
from pathlib import Path


async def main():
    """Main function to run the conversational agent."""
    SERVER_URL = "http://127.0.0.1:8000/mcp"
    
    # --- Step 1: Load environment variables from .env file ---
    env_path = Path(__file__).parent / ".env"
    if not env_path.exists():
        print(f"❌ Error: .env file not found at {env_path}")
        return
        
    load_dotenv(dotenv_path=env_path)
    
    # --- Step 2: Configure Gemini API ---
    try:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise KeyError("GEMINI_API_KEY not found in .env file")
        # Initialize Gemini client
        gemini_client = genai.Client(api_key=api_key)
        print("✅ Configured Gemini API with key from .env file")
    except KeyError as e:
        print(f"❌ Error: {e}")
        return

    # --- Step 3: Initialize the MCP Client ---
    try:
        # Create the client with the server URL
        mcp_client = Client(SERVER_URL)
        print("Creating connection to the analysis server...")
    except Exception as e:
        print(f"❌ Could not create client for the analysis server: {e}")
        return
        
    # --- Step 4: Use async context manager to handle connection lifecycle ---
    try:
        async with mcp_client as client:
            print("✅ Connected to the analysis server.")
            
            print("\n🤖 Sales Analysis Agent is ready. Ask me about the sales data!")
            print("   Type 'exit' or 'quit' to end the chat.")

            # --- Step 5: Start the Conversation Loop ---
            while True:
                try:
                    prompt = input("You: ").strip()
                    if prompt.lower() in ["exit", "quit"]:
                        print("👋 Goodbye!")
                        break

                    # Send the user's message to Gemini with the FastMCP client session
                    # This automatically handles tool discovery and invocation
                    response = await gemini_client.aio.models.generate_content(
                        model="gemini-2.5-flash-lite",
                        contents=prompt,
                        config=genai.types.GenerateContentConfig(
                            temperature=0,
                            tools=[client.session],  # Pass the FastMCP client session directly
                        ),
                    )

                    # Print Gemini's response
                    print(f"Gemini: {response.text}")

                except Exception as e:
                    print(f"An error occurred: {e}")
                    import traceback
                    traceback.print_exc()
                    
    except Exception as e:
        print(f"❌ Error during client session: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
