class ContentBlocksAgent:
    """
    Agent Responsibility:
    - Generate reusable content logic blocks
    - Blocks can be shared across multiple page templates
    """

    def run(self, product: dict) -> dict:
        return {
            "basic_info_block": self._basic_info_block(product),
            "ingredients_block": self._ingredients_block(product),
            "benefits_block": self._benefits_block(product),
            "usage_block": self._usage_block(product),
            "safety_block": self._safety_block(product),
            "pricing_block": self._pricing_block(product)
        }

    def _basic_info_block(self, product: dict) -> dict:
        return {
            "name": product["name"],
            "concentration": product["concentration"],
            "skin_type": product["skin_type"]
        }

    def _ingredients_block(self, product: dict) -> dict:
        return {
            "ingredients": product["ingredients"]
        }

    def _benefits_block(self, product: dict) -> dict:
        return {
            "benefits": product["benefits"],
            "summary": f"Helps with {', '.join(product['benefits']).lower()}."
        }

    def _usage_block(self, product: dict) -> dict:
        return {
            "instructions": product["usage"]
        }

    def _safety_block(self, product: dict) -> dict:
        return {
            "side_effects": product["side_effects"],
            "note": "Perform a patch test before full application."
        }

    def _pricing_block(self, product: dict) -> dict:
        return {
            "price": product["price"],
            "currency": "INR"
        }
