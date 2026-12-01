# integrate verification and generation retries
- Connected task_verification.py to OllamaTaskGenerator.
- Changed the generation process so that structurally valid tasks are also passed through independent execution verification.
- Implemented a retry mechanism to request replacement questions when generated exercises fail verification.
- Added a configurable maximum number of generation attempts to prevent indefinite retries.
- Introduced rejection feedback so that the model receives information about previously rejected exercises.
- Ensured that the generator only returns the requested number of verified tasks.
- Added tests to check successful verification, replacement of invalid tasks and failure when the retry limit is exhausted.
Complications encountered:
- The first implementation caught all ValueError exceptions and retried generation, including errors relating to malformed responses and unknown skill identifiers.
- This caused existing tests to fail because they expected structurally invalid responses to be rejected immediately.
- The implementation was refined to distinguish between structural validation failures and execution verification failures.
- Empty responses, malformed tasks and incorrect task counts now raise ValueError immediately.
- Only structurally valid tasks that fail execution verification trigger replacement requests.
- Re-ran the generator tests and confirmed that all 12 tests passed.
