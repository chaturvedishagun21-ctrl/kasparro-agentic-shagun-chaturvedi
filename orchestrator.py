from agents.product_parser import ProductParserAgent
from agents.question_generator import QuestionGeneratorAgent
from agents.content_blocks import ContentBlocksAgent
from agents.faq_page_agent import FAQPageAgent
from agents.product_page_agent import ProductPageAgent
from agents.comparison_page_agent import ComparisonPageAgent
import json
import os

RAW_PRODUCT_DATA = {
    "Product Name": "GlowBoost Vitamin C Serum",
    "Concentration": "10% Vitamin C",
    "Skin Type": ["Oily", "Combination"],
    "Key Ingredients": ["Vitamin C", "Hyaluronic Acid"],
    "Benefits": ["Brightening", "Fades dark spots"],
    "How to Use": "Apply 2–3 drops in the morning before sunscreen",
    "Side Effects": "Mild tingling for sensitive skin",
    "Price": 699
}


def main():
    parser_agent = ProductParserAgent()
    question_agent = QuestionGeneratorAgent()
    blocks_agent = ContentBlocksAgent()
    faq_agent = FAQPageAgent()
    product_page_agent = ProductPageAgent()
    comparison_agent = ComparisonPageAgent()

    parsed_product = parser_agent.run(RAW_PRODUCT_DATA)
    questions = question_agent.run(parsed_product)
    blocks = blocks_agent.run(parsed_product)

    faq_page = faq_agent.run(parsed_product, questions, blocks)
    product_page = product_page_agent.run(parsed_product, blocks)
    comparison_page = comparison_agent.run(parsed_product, blocks)

    os.makedirs("output", exist_ok=True)

    with open("output/faq.json", "w") as f:
        json.dump(faq_page, f, indent=2)

    with open("output/product_page.json", "w") as f:
        json.dump(product_page, f, indent=2)

    with open("output/comparison_page.json", "w") as f:
        json.dump(comparison_page, f, indent=2)

    print("Generated all pages:")
    print("- output/faq.json")
    print("- output/product_page.json")
    print("- output/comparison_page.json")


if __name__ == "__main__":
    main()
