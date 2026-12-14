<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/banner-dark.gif">
  <img src="assets/v3/banner-light.gif" alt="Ivan Sazoniuk, junior DevOps / infrastructure. Europe, open to remote. English C1, German B1. Pulpie, a pixel slime with glasses, wakes up and idles." width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/intro-dark.png">
  <img src="assets/v3/intro-light.png" alt="Hi, I'm Ivan. I set up and run production services: Linux servers, Nginx, deployments, backups, and the fix when something breaks. For two years I was the only technical owner of a client's order platform. Looking for a junior DevOps, infrastructure or production support role; building incident-lab now, Terraform and AWS next. Europe, open to remote. English C1, German B1, Ukrainian, Russian. ivan.sazoniuk@gmail.com" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/h-stack-dark.png">
  <img src="assets/v3/h-stack-light.png" alt="What I work with" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/stack-icons-dark.png">
  <img src="assets/v3/stack-icons-light.png" alt="Stack. Ops: Linux, Docker, Nginx, Git, GitHub Actions. Monitor: Prometheus, Grafana, Ansible, PostgreSQL. Languages: Python, Bash, TypeScript, JavaScript. Apps: FastAPI, Flask, SQLite, React, Electron. Also OpenCV, Playwright, SQLAlchemy, Telegram Bot API, pytest, Vite. Next: Terraform, AWS." width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/h-projects-dark.png">
  <img src="assets/v3/h-projects-light.png" alt="Projects" width="100%">
</picture>

Click a card to open the code. The notes under each card explain how it works.

<br>

<a href="https://github.com/systemfailur3/incident-lab">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/card-incident-lab-dark.png">
  <img src="assets/v3/card-incident-lab-light.png" alt="incident-lab: a small service with monitoring that I break on purpose and write runbooks for" width="100%">
</picture>
</a>

<details>
<summary><b>How incident-lab works</b></summary>
<br>

- FastAPI + PostgreSQL behind Nginx, Prometheus scrapes the app, Grafana shows request and error rates. All in docker compose.
- I break one thing at a time (stop the db, kill a container, bad config), watch what the dashboards and logs show, fix it and write down how long it took.
- First drill: with the db stopped users got 500s, but `/health` kept the app green. Now `/ready` runs `SELECT 1` and the Docker healthcheck uses it.
- Found on the way: the nginx healthcheck had failed 86 times in a row because `localhost` resolved to IPv6 in alpine.
- `ansible-playbook -i ansible/inventory.ini ansible/deploy.yml` brings it all up and fails if `/ready` or `/orders` don't answer. Runbooks are in `runbooks/`.

</details>

<br>

<a href="https://github.com/systemfailur3/kennylab">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/card-kennylab-dark.png">
  <img src="assets/v3/card-kennylab-light.png" alt="KENNYLAB: beat store inside a Telegram Mini App" width="100%">
</picture>
</a>

<details>
<summary><b>How KENNYLAB works</b></summary>
<br>

- Producers add beats through bot commands; buyers browse, listen and pay inside a Mini App.
- Covers, previews and license files stay in Telegram as `file_id`s. A small proxy streams previews and answers HTTP `Range`, so seeking in the player works.
- After payment the buyer gets the files and a generated PDF license in the chat; the owner gets a sale report.
- Runs in Docker behind Caddy, configured through `.env`. `/health` checks the database, not just the process.

</details>

<br>

<a href="https://github.com/systemfailur3/octovision">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/card-octovision-dark.png">
  <img src="assets/v3/card-octovision-light.png" alt="OctoVision: UI automation by pixels with a brightness guard" width="100%">
</picture>
</a>

<details>
<summary><b>How OctoVision works</b></summary>
<br>

<img src="https://raw.githubusercontent.com/systemfailur3/octovision/main/docs/demo.gif" alt="OctoVision demo run" width="100%">

- A flow is JSON: which button to find, where to look, how many retries, whether a step is optional or just an assertion.
- `TM_CCOEFF_NORMED` normalises brightness away. When a modal darkens the page, the button behind it still scores 1.00 and a naive bot clicks the overlay. The matcher now rejects matches that are much darker than the template.
- Between retries the runner clicks known "close" buttons, so a surprise popup doesn't end the run.
- `python -m octovision --templates demo/templates check demo/flow.json screen.png --annotate out.png` shows what the bot sees before you trust it.

</details>

<br>

<a href="https://github.com/systemfailur3/ally">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/card-ally-dark.png">
  <img src="assets/v3/card-ally-light.png" alt="Ally: desktop assistant with model failover and a locked-down local API" width="100%">
</picture>
</a>

<details>
<summary><b>How Ally works</b></summary>
<br>

- Each message is classified first: code or a long question goes to the strongest model, small talk to the fastest.
- If a model fails before its first token, the next one answers and the reply says so. A failed model sits out a cooldown that grows (60 s, 120 s, 240 s), so the next messages don't wait for the same timeout.
- The first version listened on `127.0.0.1` with `CORS: *`. Any website you opened could connect to the WebSocket and read the memory or swap API keys. Now the handshake checks the `Origin` and a per-install token that only the Electron app can read.
- API keys live in the OS keychain, the microphone stops by itself after 60 s, and memory refuses text that looks like a prompt injection.
- Runs without any model: `ALLY_TOKEN=demo python -m ally_core --demo`

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/h-activity-dark.png">
  <img src="assets/v3/h-activity-light.png" alt="Activity" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="Activity: commits in the last 12 months, public projects, last commit, recent commits and languages. Updated daily." width="100%">
</picture>

What I build next is on the [roadmap](https://github.com/users/systemfailur3/projects/2).

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/v3/h-contact-dark.png">
  <img src="assets/v3/h-contact-light.png" alt="Contact" width="100%">
</picture>

Email is the quickest: ivan.sazoniuk@gmail.com. You can also message me on LinkedIn, or [open an issue](https://github.com/systemfailur3/systemfailur3/issues/new?template=say-hi.yml) in this repo.

<a href="mailto:ivan.sazoniuk@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-ivan.sazoniuk%40gmail.com-1a7f64?style=for-the-badge&logo=gmail&logoColor=white"></a>
<a href="https://www.linkedin.com/in/systemfailur3"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-systemfailur3-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white"></a>

<sub>Tool icons from <a href="https://github.com/tandpfun/skill-icons">skill-icons</a> (MIT).</sub>
