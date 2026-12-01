# implement independent task verification
- Identified a significant weakness in the generation pipeline: a task could satisfy the required JSON structure while still containing incorrect code or an incorrect expected answer.
- Decided that generated exercises should be executed independently before being accepted.
- Created task_verification.py to implement this verification process.
- Designed the verifier to check whether the generated Python code produces the expected output.
- Introduced Python AST inspection to restrict the types of code that generated exercises can contain.
- Restricted generated code to a controlled subset of Python syntax, including basic arithmetic, conditionals, loops, comparisons, print() and range().
- Rejected potentially unsafe or unsupported operations, including imports, arbitrary function calls and while loops.
- Implemented isolated execution through a separate Python subprocess.
- Added execution safeguards, including:
  - A maximum code length.
  - A timeout.
  - CPU resource limits.
  - Output size limits.
  - A maximum cumulative loop-iteration count.
- Created a verification result model to report whether a task was valid, its actual output, expected output and any error encountered.
- Developed tests covering correct and incorrect output, multiline output, nested loops, invalid syntax, disallowed operations, excessive iterations, excessive output and execution timeouts.
- Successfully passed all 12 new verification tests.
Development consideration: This introduced an important separation of responsibilities: the LLM generates exercises, while the application independently evaluates whether those exercises are acceptable. The current execution restrictions are a controlled PoC safeguard, not a guarantee of security equivalent to a production sandbox.
