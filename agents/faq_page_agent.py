class FAQPageAgent:
    """
    Agent Responsibility:
    - Assemble FAQ page using:
        - generated questions
        - reusable content blocks
    - Output machine-readable JSON
    """

    def run(self, product: dict, questions: dict, blocks: dict) -> dict:
        faqs = []

        # Informational
        faqs.append({
            "question": questions["informational"][0],
            "answer": f"{product['name']} is a {product['concentration']} Vitamin C serum suitable for {', '.join(product['skin_type']).lower()} skin."
        })

        # Usage
        faqs.append({
            "question": questions["usage"][0],
            "answer": blocks["usage_block"]["instructions"]
        })

        # Safety
        faqs.append({
            "question": questions["safety"][0],
            "answer": blocks["safety_block"]["side_effects"]
        })

        # Benefits
        faqs.append({
            "question": "What are the benefits of this product?",
            "answer": blocks["benefits_block"]["summary"]
        })

        # Purchase
        faqs.append({
            "question": questions["purchase"][0],
            "answer": f"The price of {product['name']} is ₹{blocks['pricing_block']['price']}."
        })

        return {
            "page_type": "faq",
            "product_name": product["name"],
            "faqs": faqs
        }
