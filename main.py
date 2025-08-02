import requests
from agents import Agent, Runner, function_tool
from connection import config

@function_tool
def product_hunt(category: str = "", max_price: float = 0.0):
    url = "https://next-ecommerce-template-4.vercel.app/api/product"
    response = requests.get(url)
    products = response.json().get("products", [])

    filtered = []

    for product in products:
        try:
            price = float(product["price"])
        except ValueError:
            continue

        matches_category = category.lower() in product["name"].lower() or category.lower() in product["category"].lower()
        matches_price = price <= max_price if max_price > 0 else True

        if matches_category and matches_price:
            filtered.append(product)
    
    if not filtered:
        return "No matching products found."
    
    result = "\n".join([f"- {p['name']} | ${p['price']} | {p.get('rating', 'N/A')}" for p in filtered])
    return f"Here are some matching products:\n{result}"

agent = Agent(
    name="Product Hunt Agent",
    instructions="You are a smart shopping assistant. Use the product tool to help users find items under a budget, by category, etc.",
    tools=[product_hunt],
)

query = "I want a Chair under 1000"
result = Runner.run_sync(agent, query, run_config=config)
print(result.final_output)