Local ACMOJ client stub

- This is a local stub to simulate submission flow when ACMOJ API endpoints are not directly accessible.
- Use commands:

  - `python3 submit_acmoj/acmoj_client.py submit --problem-id 2532 --repo-url <git_url>`
  - `python3 submit_acmoj/acmoj_client.py status --submission-id <id>`
  - `python3 submit_acmoj/acmoj_client.py abort --submission-id <id>`

- It writes a log to `submission_ids.log` in workspace root for evaluation scripts.
- When real ACMOJ endpoints are available, replace the stubbed network calls with actual API requests.

