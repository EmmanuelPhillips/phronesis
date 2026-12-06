# experiment 4: end-to-end workflow integration

- **Objective:** Evaluate whether the exercise generation, validation, execution verification, database storage, retrieval and adaptive selection components work together correctly.
- **Approach:** Created a deterministic integration test using three predefined Python code-tracing exercises. Exercises were parsed and structurally validated, execution-verified, stored in an isolated SQLite database, retrieved and passed to the adaptive task selector.
- **Results:**
  - JSON parsing and structural validation: 3/3 exercises accepted.
  - Execution verification: 3/3 exercises passed.
  - Database storage and retrieval: 3/3 exercises successfully stored and retrieved.
  - Adaptive selection: correctly selected the easiest exercise associated with the learner's weakest skill.
  - Overall integration checks: 4/4 passed (100%).
- **Regression testing:** Full pytest suite passed after implementation of the experiment.
- **Output:** `evaluation/integration_results.csv`.

## Complications encountered

- The integration test uses predefined JSON rather than live Ollama output. This ensures reproducibility and isolates the downstream workflow from LLM variability.
- Live LLM generation reliability was evaluated separately in Experiment 1.
- The experiment verifies technical integration, not educational effectiveness or improvements in learner comprehension.
- The small number of deterministic exercises limits the conclusions that can be drawn about performance under larger workloads.
