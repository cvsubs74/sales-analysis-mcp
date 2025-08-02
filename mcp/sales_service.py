import pandas as pd
import numpy as np
from fastmcp import FastMCP, Settings

# --- Step 1: Initialize FastMCP ---
# We create an instance of the FastMCP class, which will manage our tools.
mcp = FastMCP(name="Sales Analysis Service")

# --- Step 2: Load the Data ---
# We use pandas to load our sales data from the CSV file.
# This data will be accessible to all our analysis tools.
import os

# Get the absolute path to the CSV file
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
csv_path = os.path.join(project_root, 'data', 'sales_data.csv')

try:
    sales_df = pd.read_csv(csv_path)
    # Calculate a 'Total Revenue' column for easier calculations later.
    sales_df['Total Revenue'] = sales_df['Price'] * sales_df['Units Sold']
except FileNotFoundError:
    print(f"Error: '{csv_path}' not found. Make sure the data directory exists.")
    exit()

# --- Step 3: Define Analysis Tools with @mcp.tool ---
# The @mcp.tool decorator turns a regular Python function into a tool
# that an AI or another service can discover and use.

# Helper function to convert numpy types to Python native types
def convert_numpy_types(obj):
    """Convert numpy types to Python native types for JSON serialization."""
    if isinstance(obj, np.integer):
        return int(obj)
    elif isinstance(obj, np.floating):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {k: convert_numpy_types(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(i) for i in obj]
    elif isinstance(obj, pd.Series):
        return convert_numpy_types(obj.to_dict())
    else:
        return obj

@mcp.tool
def get_total_revenue() -> float:
    """Calculates the total revenue from all sales."""
    print("Tool 'get_total_revenue' was called.")
    total_revenue = sales_df['Total Revenue'].sum()
    # Convert numpy.int64/float64 to Python native float
    return float(total_revenue)

@mcp.tool
def get_sales_by_product(product_name: str) -> dict:
    """
    Gets sales data for a specific product.
    Args:
        product_name: The name of the product to search for (e.g., 'Laptop', 'Mouse').
    """
    print(f"Tool 'get_sales_by_product' was called with product: {product_name}")
    product_data = sales_df[sales_df['Product'].str.lower() == product_name.lower()]
    if product_data.empty:
        return {"error": f"Product '{product_name}' not found."}
    # Convert numpy types in the dictionary to Python native types
    result = product_data.to_dict('records')
    return convert_numpy_types(result)

@mcp.tool
def get_top_selling_products(n: int = 3) -> dict:
    """
    Finds the top N selling products based on total revenue.
    Args:
        n: The number of top products to return. Defaults to 3.
    """
    print(f"Tool 'get_top_selling_products' was called with n={n}")
    top_products = sales_df.groupby('Product')['Total Revenue'].sum()
    top_products = top_products.nlargest(n)
    # Convert numpy types in the dictionary to Python native types
    result = top_products.to_dict()
    return convert_numpy_types(result)

# --- Step 4: Run the Server ---
# This part starts the server, making the tools available for other services
# to connect to. It will print the address it's running on.
if __name__ == "__main__":
    print("Starting FastMCP analysis server on http://127.0.0.1:8000...")
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8000)
