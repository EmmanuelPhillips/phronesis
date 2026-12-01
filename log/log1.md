# Project conception and initial planning
Identified a potential problem with using AI coding assistants: learners can become overly reliant on generated code and gradually lose the ability to independently understand, trace and reason about programs.

Developed the idea for Phronesis, an adaptive programming practice application designed to reinforce programming comprehension through short, targeted exercises.

Decided that the application should use a learner model to estimate a user's understanding of different programming skills rather than simply tracking their overall score.

Established the initial learning approach:
- Present programming exercises.
- Ask learners to predict program output, identify problems, or reason about code.
- Provide progressive hints when learners struggle.
- Track performance over time.
- Select subsequent exercises based on areas of weaker understanding.

Chose Bayesian Knowledge Tracing (BKT) as the initial approach for modelling learner mastery.

Decided to use a large language model to generate programming exercises, with validation mechanisms to reduce the risk of incorrect or unsuitable questions.

Established Python, SQLite and Streamlit as the initial technology stack.
