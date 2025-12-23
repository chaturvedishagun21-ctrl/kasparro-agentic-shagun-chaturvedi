class ProductPageAgent:
    """
    Agent Responsibility:
    - Assemble product description page
    - Use reusable content blocks
    - Output structured JSON
    """

    def run(self, product: dict, blocks: dict) -> dict:
        return {
            "page_type": "product_page",
            "title": product["name"],
            "description": (
                f"{product['name']} is a {product['concentration']} serum "
                f"designed for {', '.join(product['skin_type']).lower()} skin."
            ),
            "ingredients": blocks["ingredients_block"]["ingredients"],
            "benefits": blocks["benefits_block"]["benefits"],
            "usage": blocks["usage_block"]["instructions"],
            "safety_information": blocks["safety_block"],
            "pricing": blocks["pricing_block"]
        }
