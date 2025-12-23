class QuestionGeneratorAgent:
    """
    Agent Responsibility:
    - Generate categorized user questions
    - Based ONLY on provided product data
    - No answers, no external facts
    """

    def run(self, product: dict) -> dict:
        product_name = product["name"]

        return {
            "informational": [
                f"What is {product_name}?",
                f"What does the concentration mean in {product_name}?",
                f"Who is {product_name} suitable for?"
            ],
            "usage": [
                f"How should I use {product_name}?",
                f"When should {product_name} be applied?",
                f"How many drops of {product_name} should I use?"
            ],
            "safety": [
                f"Does {product_name} have any side effects?",
                f"Is {product_name} safe for sensitive skin?",
                f"What should I expect when using {product_name} for the first time?"
            ],
            "purchase": [
                f"What is the price of {product_name}?",
                f"Is {product_name} worth buying?",
                f"Who should buy {product_name}?"
            ],
            "comparison": [
                f"How is {product_name} different from other Vitamin C serums?",
                f"How does {product_name} compare to similar products?",
                f"What makes {product_name} unique?"
            ]
        }
