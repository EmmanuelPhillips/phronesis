# Implement BKT

- Developed the initial BKT implementation in knowledge_tracing.py.
- Created configurable BKT parameters:
  - Initial mastery probability.
  - Learning rate.
  - Guess probability.
  - Slip probability.
- Implemented the Bayesian update process to estimate the probability that a learner has mastered a particular skill after an attempt.
- Incorporated both correct and incorrect responses into the mastery calculation.
- Added the learning transition probability so that mastery could increase even when the learner was initially estimated to have limited knowledge.
- Wrote tests to validate the mathematical behaviour of the implementation.
- Tested that correct responses generally increased mastery and incorrect responses decreased it.
- Verified that repeated correct responses could progressively increase mastery above 80%.
Development consideration: This established the mathematical foundation for personalising exercise selection. It also highlighted that mastery is an estimate rather than a direct measurement of someone's actual knowledge.
