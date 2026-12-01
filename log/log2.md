# Project structure and foundations
- Created the GitHub repository EmmanuelPhillips/phronesis.
- Set up the local project environment on macOS using Python 3.12 and a virtual environment.
- Installed the initial dependencies and configured requirements.txt.
- Created the project structure, separating application code, core logic, tests, scripts and data.
- Established a testing workflow using pytest.
- Created the initial data models using Python dataclasses:
  - Skill
  - Task
  - Learner
  - Attempt
  - Mastery
- Used these models to establish the core entities and relationships within Phronesis.
Development consideration: Separating the application into modules early on helped avoid putting all the functionality into a single Streamlit script. This made individual components easier to test and maintain.
