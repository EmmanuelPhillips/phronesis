# log22 – application improvements and deployment

## work completed

- Improved the Streamlit application's introduction to explain Phronesis and how users interact with it.
- Added a "How does it work?" section explaining the exercise workflow, hints, feedback and adaptive learning.
- Implemented a learner progress visualisation displaying estimated mastery for each skill.
  - Retrieved mastery records from the database using a new `get_learner_mastery()` repository function.
  - Displayed mastery estimates as progress bars and percentages.
  - Added an informational message for learners who have not completed any exercises.
- Deployed the application to Streamlit Community Cloud.
  - Connected the GitHub repository and configured the application entry point.
  - Fixed a Python import issue by explicitly adding the project root to `sys.path`.
  - Introduced a demo mode to hide local AI generation functionality on the hosted version, as Ollama runs locally.
  - Confirmed that the deployed application loads and the seeded exercises are available.
- Began developing a static project website using GitHub Pages.
  - Created a proposed `docs/index.html` landing page.
  - Added sections explaining the problem, proposed solution and key features.
  - Previewed the page locally.

## complications encountered

- The initial Streamlit Cloud deployment failed because the application could not locate the `phronesis` package. This was resolved by explicitly adding the repository root to the Python module search path.
- Ollama is not available as part of the Streamlit Cloud deployment. A demo mode was therefore introduced so that users can interact with the existing exercises without requiring local LLM access.
- Streamlit Community Cloud uses an ephemeral filesystem, meaning SQLite data may not persist across application restarts or redeployments. This remains a limitation of the hosted demonstration.

## next steps

- Complete and publish the GitHub Pages website.
- Add a dedicated test for the new `get_learner_mastery()` repository function.
- Consider adding screenshots, architecture diagrams and evaluation results to the project website.
- Continue testing the application and documenting any remaining limitations.
