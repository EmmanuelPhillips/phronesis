# integrate generated tasks with database and adaptive selection
- Created `create_tasks()` in repository.py to persist multiple generated tasks in a single database transaction.
- Implemented batch-level rollback so that if any task fails to save, all changes from that batch are reverted.
- Updated `TaskGenerationService` to pass generated tasks to `create_tasks()` rather than saving them individually.
- Created `generation_service.py` to separate task generation from database persistence.
- Added tests using a FakeGenerator to simulate successful generation and generation failures without requiring Ollama.
- Tested successful task persistence and preservation of task-to-skill relationships.
- Added a test to verify that generation failures do not result in database writes.
- Added a batch rollback test using an invalid skill reference to trigger a SQLite foreign-key constraint violation.
- Added an integration test confirming that a generated task can be retrieved from SQLite and selected by the adaptive task selector.

Complications encountered:
- Initially, tasks were saved individually, meaning a failure partway through a batch could leave previously generated tasks in the database.
- Introduced `create_tasks()` to ensure the entire batch is handled within one transaction.
- Used a fake generator in the tests to isolate database and service behaviour from the local LLM.
- Re-ran the complete test suite and confirmed that all 84 tests passed.
