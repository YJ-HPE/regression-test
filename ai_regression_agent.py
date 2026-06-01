import json
import re
import subprocess

import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions


def run_pytest():
    process = subprocess.run(
        ["python3", "-m", "pytest", "-q", "test_app.py"],
        capture_output=True,
        text=True,
    )
    return process.returncode, process.stdout + process.stderr


def query_documentation(query: str) -> str:
    client = chromadb.PersistentClient(
        path="./mock_vault",
        settings=Settings(chroma_db_impl="duckdb+parquet", persist_directory="./mock_vault"),
    )
    embed = embedding_functions.FakeEmbeddingFunction()
    collection = client.get_collection(name="order_docs")

    results = collection.query(
        query_texts=[query],
        n_results=1,
    )

    if results and results.get("documents"):
        chunk = results["documents"][0][0]
        return chunk
    return "No documentation chunk found."


def parse_failure_log(log: str) -> str:
    match = re.search(r"E\s+KeyError: 'discount_pct'|KeyError: 'discount_pct'", log)
    if match:
        return "Detected KeyError caused by missing coupon schema key 'discount_pct'."
    if "out of stock" in log.lower():
        return "Detected out-of-stock failure in order validation."
    return "Test failed for an unknown reason."


def build_rewrite_plan() -> dict:
    return {
        "step_1": "Open app.py and inspect the coupon_db schema definition.",
        "step_2": "Change the coupon entry to include 'discount_pct' instead of 'promo_value' so it matches the engineering spec.",
        "step_3": "Verify checkout() reads coupon['discount_pct'] and use that value to compute discount_amount.",
        "step_4": "Run pytest again and ensure test_invalid_discount() now passes by computing the discount from the correct key.",
    }


def main():
    returncode, raw_log = run_pytest()

    print("\n===== RAW TEST FAILURE LOG =====\n")
    print(raw_log)

    if returncode != 0:
        print("\n===== PARSED FAILURE =====\n")
        print(parse_failure_log(raw_log))

        print("\n===== QUERYING LOCAL VECTOR DB =====\n")
        doc = query_documentation("coupon payload schema specification")
        print(doc)

        print("\n===== PSEUDO-CODE REWRITE PLAN =====\n")
        print(json.dumps(build_rewrite_plan(), indent=2))
    else:
        print("All tests passed. No regression detected.")


if __name__ == "__main__":
    main()
