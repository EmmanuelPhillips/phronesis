# evaluate exercise verification

- Evaluated the exercise verification process using 11 controlled test cases.
- Tested acceptance of valid Python loops, conditionals and variable assignments.
- Tested rejection of invalid Python syntax and unsupported functionality.
- Tested protection against overwriting built-in functions.
- Tested detection of incorrect expected answers and runtime exceptions.
- Tested rejection of unsupported task types.
- Tested the execution worker's maximum iteration limit of 100,000.
- Tested the execution worker's output size limit of 65,536 bytes.
- All 11 test cases produced the expected verification outcomes.
- Achieved a 100% test success rate.
- Saved experimental results to `evaluation/verification_results.csv`.

Complications encountered:
- Unsupported task types raise a ValueError rather than returning a TaskVerificationResult. Added exception handling to the evaluation runner.
- Additional test cases were introduced to assess execution resource limits.

Limitations:
- Evaluation used 11 manually constructed test cases rather than a large dataset of generated exercises.
- Each verification behaviour was tested using a limited number of examples.
- Passing these tests does not establish that the execution environment is completely secure against malicious code.
- The experiment evaluates technical verification behaviour, not the educational quality of generated exercises.
