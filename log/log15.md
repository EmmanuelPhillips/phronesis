# improve adaptive task selection
- Updated the task selector to prioritise uncompleted exercises for the learner's weakest skill.
- Added a fallback to uncompleted exercises across other skills when the weakest skill has no remaining exercises.
- Ensured the selector repeats an exercise only when all available exercises have been attempted.
- Added tests covering weakest-skill selection, uncompleted-task prioritisation, and the absence of available tasks.
- Ran the full test suite and confirmed that all 89 tests passed.

Complications encountered:
- The selector repeatedly returned the easiest exercise for the weakest skill, even when uncompleted exercises existed for other skills.
- Updated the selection logic to avoid unnecessary repetition while preserving weakest-skill prioritisation.
- Re-ran the full test suite and confirmed that all 89 tests passed.
