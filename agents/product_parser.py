class ProductParserAgent:
    """
    Agent Responsibility:
    - Parse raw product input
    - Normalize it into a clean internal model
    """

    def run(self, raw_data: dict) -> dict:
        return {
            "name": raw_data.get("Product Name"),
            "concentration": raw_data.get("Concentration"),
            "skin_type": raw_data.get("Skin Type", []),
            "ingredients": raw_data.get("Key Ingredients", []),
            "benefits": raw_data.get("Benefits", []),
            "usage": raw_data.get("How to Use"),
            "side_effects": raw_data.get("Side Effects"),
            "price": raw_data.get("Price")
        }
