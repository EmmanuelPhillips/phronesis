# log23 – public deployment and project completion

## work completed

- Published the Phronesis project website using GitHub Pages.
  - Configured GitHub Pages to deploy from the `main` branch and `/docs` directory.
  - Confirmed that the website is publicly accessible.
  - Verified that the demo link successfully opens the hosted application.
- Completed the initial public deployment of the Phronesis application using Streamlit Community Cloud.
- Confirmed that users can access the application online and interact with the seeded programming exercises without installing any software.
- Established two potential ways to use Phronesis:
  - Hosted demonstration: users access the application through a browser without configuring a local environment.
  - Local deployment: users can clone the GitHub repository, install the Python dependencies, configure Ollama and run the application with locally generated exercises.
- Reviewed the current limitations of the hosted demonstration, particularly the lack of persistent learner accounts and continuity of progress across sessions or deployments.

## complications and limitations

- The hosted application does not currently synchronise learner progress across devices or sessions.
- Streamlit Community Cloud uses ephemeral local storage, meaning SQLite data may be lost following a restart or redeployment.
- The hosted demonstration does not provide AI exercise generation because Ollama is configured to run locally rather than on Streamlit Community Cloud.
- A more robust deployment would require persistent database storage and a learner authentication system.

## next steps

- Begin writing the IOT6000U A002 project report.
- Document the technical architecture, implementation decisions and evaluation results.
- Evaluate the privacy and security implications of executing generated code and storing learner data.
- Discuss deployment limitations and possible future improvements.
