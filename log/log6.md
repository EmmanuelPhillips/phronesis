# developing adaptive task selector
Implemented task_selector.py to determine which exercise should be presented next.

Designed the selector around the learner's weakest estimated skill.

Implemented logic to retrieve mastery values for the skills associated with available exercises.

Added a default mastery probability for skills without an existing learner record.

Designed the selection process to prioritise the weakest skill.

Added logic to select the easiest unattempted exercise associated with that skill.

Implemented fallback behaviour so that exercises can be repeated when all matching exercises have already been attempted.

Added deterministic tie-breaking to make selection behaviour predictable and easier to test.

Developed integration tests to demonstrate that improving mastery in one skill could cause the selector to prioritise another weaker skill.
