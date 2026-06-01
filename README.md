# AI Regression Test Agent

Small utility to detect and propose fixes for regressions in a simple order-processing service.

**Project:** A lightweight Python agent that runs the test suite, parses failures, queries a local vector store for documentation, and generates a short rewrite plan to fix schema mismatches.

**Quick Start**

- Prerequisites: Python 3.8+ and `pip`.

- Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install chromadb pytest
```

- Initialize the local vector DB (creates `./mock_vault`):

```bash
python init_vector_db.py
```

- Run the regression test agent (runs pytest and prints diagnostics):

```bash
python ai_regression_agent.py
```

**Run Tests**

```bash
python -m pytest -q
```

**Files**

- [ai_regression_agent.py](ai_regression_agent.py): Test-run wrapper, failure parser, vector DB query and rewrite-plan generator.
- [app.py](app.py): Simple `OrderProcessor` implementation used by tests.
- [init_vector_db.py](init_vector_db.py): Creates the local ChromaDB collection with documentation chunks.
- [test_app.py](test_app.py): Pytest test suite that reproduces the regression scenario.

**Notes**

- The project uses a mock local ChromaDB (`./mock_vault`) and a `FakeEmbeddingFunction` for offline documentation lookup.
- Adjust dependency installation as needed for your environment.

**Next steps**

- Update `app.py` to ensure the coupon schema matches the tests (see `init_vector_db.py` docs for the expected `discount_pct` key).