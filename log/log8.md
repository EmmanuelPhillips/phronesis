# implement answer evaluation
Developed evaluation.py to separate answer evaluation from the Streamlit interface.

Implemented output normalisation to avoid treating irrelevant whitespace differences as incorrect answers.

Preserved meaningful line breaks so that multiline program output could still be evaluated accurately.

Implemented short-answer normalisation using case-insensitive comparisons and whitespace handling.

Created separate evaluation functions for output prediction and short-answer tasks.

Added a common evaluation function that dispatches to the appropriate evaluator based on task type.

Added tests for correct answers, incorrect answers, whitespace handling and unsupported task types.
