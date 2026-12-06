# evaluate AI exercise generation

- Evaluated AI exercise generation using Qwen2.5-Coder 7B through Ollama.
- Configured five experimental runs, requesting five Python loop exercises per run at difficulty level 3.
- Used a maximum of three generation attempts per run and a temperature setting of 0.
- Implemented a recording client to capture Ollama calls and generation response times.
- Completed all five measured runs successfully, generating 25 exercises in total.
- Confirmed that all 25 returned exercises passed syntax validation and execution verification.
- No generation retries were required across the five runs.
- Calculated an average generation time of 78.26 seconds, a median of 79.45 seconds and a population standard deviation of 3.73 seconds.
- Achieved a 100% batch success rate across the five runs.
- Saved experimental results to `evaluation/generation_results.csv`.

Complications encountered:
- Initial evaluation attempts failed because the local Ollama server was not running.
- Started the Ollama server and successfully repeated the experiment.
- Identified that the initial results recorded batch success and generation time but did not include statistical analysis.
- Added automated calculation of mean, median and population standard deviation to improve the evaluation summary.

Limitations:
- Only five measured runs were conducted.
- Evaluation focused on Python loop exercises at difficulty level 3.
- Successful execution and validation do not establish pedagogical quality or improvements in learner performance.
