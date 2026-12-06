# evaluate adaptive task selection

- Evaluated the adaptive task selector using six controlled scenarios.
- Created an isolated SQLite evaluation database containing three skills and seven fixed exercises.
- Created separate learner profiles to prevent attempt histories from affecting other scenarios.
- Tested weakest-skill prioritisation using different mastery probabilities.
- Tested preference for unattempted exercises within the weakest skill.
- Tested fallback behaviour when all exercises for the weakest skill had been attempted.
- Tested exercise repetition when every available exercise had been attempted.
- Tested alphabetical tie-breaking when skills had equal mastery probabilities.
- Tested default mastery probabilities when no mastery records existed.
- All six scenarios passed, achieving a 100% selection success rate.
- Saved the results to `evaluation/selection_results.csv`.

Complications encountered:
- Initially defined the evaluation task creation function twice; removed the duplicate definition.
- No implementation failures occurred during the final experiment.

Limitations:
- Evaluation used six predefined scenarios and a small, fixed exercise dataset.
- The experiment verifies expected selection behaviour but does not measure learning improvements.
- Learner mastery probabilities and attempt histories were simulated rather than collected from real participants.
