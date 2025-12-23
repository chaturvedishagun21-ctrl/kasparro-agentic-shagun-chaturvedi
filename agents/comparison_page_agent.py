class ComparisonPageAgent:
    """
    Agent Responsibility:
    - Generate a comparison page between:
        - Product A (GlowBoost)
        - Product B (fictional)
    - Output structured JSON
    """

    def run(self, product: dict, blocks: dict) -> dict:
        fictional_product_b = {
            "name": "RadiantC Serum",
            "concentration": "8% Vitamin C",
            "ingredients": ["Vitamin C", "Niacinamide"],
            "benefits": ["Brightening"],
            "price": 799
        }

        return {
            "page_type": "comparison_page",
            "product_a": {
                "name": product["name"],
                "concentration": product["concentration"],
                "ingredients": blocks["ingredients_block"]["ingredients"],
                "benefits": blocks["benefits_block"]["benefits"],
                "price": blocks["pricing_block"]["price"]
            },
            "product_b": fictional_product_b,
            "comparison_summary": {
                "price_difference": fictional_product_b["price"] - blocks["pricing_block"]["price"],
                "ingredient_difference": {
                    "product_a_only": list(
                        set(blocks["ingredients_block"]["ingredients"])
                        - set(fictional_product_b["ingredients"])
                    ),
                    "product_b_only": list(
                        set(fictional_product_b["ingredients"])
                        - set(blocks["ingredients_block"]["ingredients"])
                    )
                }
            }
        }
