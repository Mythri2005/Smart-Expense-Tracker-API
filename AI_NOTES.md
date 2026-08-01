# AI Usage Notes

## 1. Generated vs. Hand-Written Code
- AI-generated: the initial FastAPI project structure, route skeletons, and the first version of the expense model.
- Hand-written and refined: the final storage normalization logic, category-based filtering, summary aggregation, and the test setup so the API behaves correctly for both API requests and pytest.

## 2. Validation and Changes Made
- I validated the implementation by running the test suite and fixing the actual failure points rather than leaving the earlier placeholder route names and typoed variable references in place.
- I also corrected the test harness so each test starts with a clean in-memory store and the delete route matches the implemented endpoint.

## 3. Suggestions I Did Not Use
- I did not add a database layer such as SQLite or SQLAlchemy because the assignment explicitly allows in-memory storage and keeping the solution lightweight was the simpler and more reliable choice for this project.