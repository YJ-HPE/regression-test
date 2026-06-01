import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions


def main():
    """Create a local ChromaDB vector store containing order documentation."""
    client = chromadb.PersistentClient(
        path="./mock_vault",
        settings=Settings(chroma_db_impl="duckdb+parquet", persist_directory="./mock_vault"),
    )

    embed = embedding_functions.FakeEmbeddingFunction()
    collection = client.get_or_create_collection(name="order_docs", embedding_function=embed)

    documents = [
        "# Order Service Design\n\nThe e-commerce order service accepts payloads containing items, quantities, and an optional coupon_code. Inventory status is validated during checkout.",
        "# Coupon System Specification\n\nThe order payload expects coupon data mapped under the key 'discount_pct'. Coupons are stored in the service as dictionaries keyed by coupon code, and the checkout flow applies subtotal * discount_pct.",
        "# Inventory and Stock Management\n\nThe system should reject orders when requested quantity exceeds available stock, with clear out-of-stock validation for each product_id.",
    ]

    ids = ["doc1", "doc2", "doc3"]
    metadatas = [
        {"type": "design_note", "section": "order_service"},
        {"type": "engineer_spec", "section": "coupon_system"},
        {"type": "validation_note", "section": "inventory_management"},
    ]

    collection.add(documents=documents, metadatas=metadatas, ids=ids)
    client.persist()
    print("Created mock vector database at ./mock_vault with 3 documentation chunks.")


if __name__ == "__main__":
    main()
