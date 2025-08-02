# Sales Analysis MCP

A conversational sales data analysis system using FastMCP and Google Gemini AI.

## Project Structure

- `data/` - Contains the sales data CSV file
- `mcp/` - Contains the FastMCP server code for sales analysis tools
- `client/` - Contains the client code for interacting with the MCP server and Gemini AI

## Setup

1. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up your Gemini API key:
   - Create a `.env` file in the `client` directory
   - Add your Gemini API key: `GEMINI_API_KEY=your_api_key_here`

## Running the Application

1. Start the MCP server:
   ```
   python mcp/sales_service.py
   ```

2. In a separate terminal, run the client:
   ```
   python client/sales_agent.py
   ```

3. Interact with the sales analysis agent by asking questions about the sales data.

## Available Tools

The MCP server exposes the following tools:

- `get_total_revenue()` - Calculates the total revenue from all sales
- `get_sales_by_product(product_name)` - Gets sales data for a specific product
- `get_top_selling_products(n)` - Finds the top N selling products based on total revenue

## Technologies Used

- FastMCP for client-server communication
- Google Gemini AI for conversational interface
- Pandas for data analysis
- Python-dotenv for environment variable management
