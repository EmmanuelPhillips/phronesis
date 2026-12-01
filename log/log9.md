# develop task validation
Recognised that LLM-generated exercises could contain invalid structures, unsupported task types or references to skills that did not exist in the application.

Created task_validation.py to establish rules that generated tasks must satisfy.

Defined the supported task types and difficulty range.

Implemented checks for:
- Required task identifiers and descriptions.
- Supported task types.
- Valid difficulty values.
- Required code for output-prediction tasks.
- Existing and unique skill identifiers.
- Valid hints.

Explicitly rejected Boolean values where an integer difficulty level was expected.

Added a dedicated test suite to check both valid and invalid generated tasks.
