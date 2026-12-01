# develop streamlit app
- Created the initial user interface in app/main.py using Streamlit.
- Connected the interface to the database, learner service, task selector and evaluation module.
- Implemented learner initialisation so that a local learner record is created when the application starts.
- Added functionality to display:
  - Exercise title and description.
  - Programming code.
  - Exercise difficulty.
  - Hints.
  - Answer submission.
  - Assessment feedback.
  - Learner mastery information.
- Implemented session-state tracking to preserve information between Streamlit reruns.
- Added progressive hint functionality, allowing learners to reveal hints individually.
- Recorded submitted answers as attempts, including correctness, hint usage and duration.
- Connected submissions to the learner service so that mastery estimates update automatically.
- Integrated the adaptive selector so that the next exercise is influenced by previous performance.
Complications encountered:
- Initially encountered a ModuleNotFoundError when launching the application because Python could not resolve the local phronesis package.
- Resolved this by launching Streamlit through the active Python environment using:
  python -m streamlit run app/main.py
- Encountered an issue where Streamlit retained an old answer when moving to a new exercise.
- Resolved this by assigning unique widget keys based on the task ID.
- Encountered an unsupported task-type error when the application attempted to evaluate predict_output tasks.
- Updated the evaluation logic to support predict_output alongside the existing output-prediction and short-answer evaluation functionality.
