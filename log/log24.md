### Learner data deletion

- Implemented a **Delete my data** feature in the Streamlit sidebar.
- Added a confirmation step to prevent accidental deletion.
- Created `delete_learner_data()` in the repository layer to remove the learner's record and associated attempts.
- Mastery records are removed through the database's foreign-key cascade.
- Shared exercises and skills are preserved.
- After deletion, a new learner ID is generated and the session state is reset, clearing the current exercise, hints and previous feedback.
- Added a repository test covering deletion and verifying that shared application data remains intact.
- Tested the feature successfully through the Streamlit interface.

**Outcome:** Learners can delete their own stored learning history and restart with a clean session, improving transparency and control over personal learning data.
