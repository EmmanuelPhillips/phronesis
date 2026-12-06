### security testing

- Added an SQL injection test to `tests/test_repository.py`.
- Supplied a malicious-looking learner name containing SQL commands (`'; DROP TABLE learners; --`).
- Verified that the value was stored and retrieved literally.
- Confirmed that the `learners` table remained intact.
- The test passed, providing evidence that parameterised SQL queries prevent this input from being interpreted as an executable SQL statement.

**Limitations:**
- This test covers one SQL injection scenario, not every possible database attack.
- Parameterised queries do not provide authentication, authorisation or encryption at rest.
