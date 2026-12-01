# connected learner performance to database
- Developed learner_service.py to connect the BKT implementation with persisted learner data.
- Implemented functionality to retrieve existing mastery records for a learner.
- Added logic to initialise mastery using the configured initial probability when a learner encounters a skill for the first time.
- Connected assessment attempts to mastery updates.
- Implemented persistence of updated mastery probabilities back into SQLite.
- Tested the service independently to ensure that attempts resulted in the expected changes to stored mastery.
Current limitation identified: When an exercise is associated with multiple skills, the current implementation applies the same correctness observation to every associated skill. This is a simplification of the learning model and could be improved in future development.
