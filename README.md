<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pulpie-hero-dark.gif">
  <img src="assets/pulpie-hero-light.gif" alt="Ivan Sazoniuk, Technical Application Support. Europe, open to remote. English C1, German B1. Pulpie the slime wakes up, then idles with a bug floating inside." width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/whatido-dark.png">
  <img src="assets/whatido-light.png" alt="What I do: find the cause, automate routine, build small tools, write it down." width="100%">
</picture>

### What I work with

<b>Languages</b><br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?perline=12&i=py,ts,js,bash&theme=dark">
  <img src="https://skillicons.dev/icons?perline=12&i=py,ts,js,bash&theme=light" alt="Languages: py, ts, js, bash">
</picture>

<b>Backend and data</b><br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?perline=12&i=fastapi,flask,sqlite,postgres&theme=dark">
  <img src="https://skillicons.dev/icons?perline=12&i=fastapi,flask,sqlite,postgres&theme=light" alt="Backend and data: fastapi, flask, sqlite, postgres">
</picture>

<b>Desktop, web and automation</b><br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?perline=12&i=react,electron,vite,tailwind,opencv&theme=dark">
  <img src="https://skillicons.dev/icons?perline=12&i=react,electron,vite,tailwind,opencv&theme=light" alt="Desktop, web and automation: react, electron, vite, tailwind, opencv">
</picture>

<b>Ops and tools</b><br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?perline=12&i=linux,docker,nginx,git,githubactions&theme=dark">
  <img src="https://skillicons.dev/icons?perline=12&i=linux,docker,nginx,git,githubactions&theme=light" alt="Ops and tools: linux, docker, nginx, git, githubactions">
</picture>

### Projects

Every project started from a real problem. Click a card for the code, or open the notes under it.

<br>

<a href="https://github.com/systemfailur3/ally">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-ally-dark.png">
  <img src="assets/card-ally-light.png" alt="Ally: desktop assistant with model failover and a locked-down local API" width="100%">
</picture>
</a>

<details>
<summary><b>How Ally works</b> · routing, failover, and the localhost hole</summary>
<br>

- Each message is classified first: code or a long question goes to the strongest model, small talk to the fastest.
- If a model fails before its first token, the next one answers and the reply says so. A failed model sits out a cooldown that grows (60 s, 120 s, 240 s), so the next messages don't wait for the same timeout.
- The first version listened on `127.0.0.1` with `CORS: *`. Any website you opened could connect to the WebSocket and read the memory or swap API keys. Now the handshake checks the `Origin` and a per-install token that only the Electron app can read.
- API keys live in the OS keychain, the microphone stops by itself after 60 s, and memory refuses text that looks like a prompt injection.
- Runs without any model: `ALLY_TOKEN=demo python -m ally_core --demo`

</details>

<br>

<a href="https://github.com/systemfailur3/octovision">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-octovision-dark.png">
  <img src="assets/card-octovision-light.png" alt="OctoVision: UI automation by pixels with a brightness guard" width="100%">
</picture>
</a>

<details>
<summary><b>How OctoVision works</b> · and why "success" can be a lie</summary>
<br>

<img src="https://raw.githubusercontent.com/systemfailur3/octovision/main/docs/demo.gif" alt="OctoVision demo run" width="100%">

- A flow is JSON: which button to find, where to look, how many retries, whether a step is optional or just an assertion.
- `TM_CCOEFF_NORMED` normalises brightness away. When a modal darkens the page, the button behind it still scores 1.00 and a naive bot clicks the overlay. The matcher now rejects matches that are much darker than the template.
- Between retries the runner clicks known "close" buttons, so a surprise popup doesn't end the run.
- `python -m octovision --templates demo/templates check demo/flow.json screen.png --annotate out.png` shows what the bot sees before you trust it.

</details>

<br>

<a href="https://github.com/systemfailur3/kennylab">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-kennylab-dark.png">
  <img src="assets/card-kennylab-light.png" alt="KENNYLAB: beat store inside a Telegram Mini App" width="100%">
</picture>
</a>

<details>
<summary><b>How KENNYLAB works</b> · a shop that never leaves Telegram</summary>
<br>

- Producers add beats through bot commands; buyers browse, listen and pay inside a Mini App.
- Covers, previews and license files stay in Telegram as `file_id`s. A small proxy streams previews and answers HTTP `Range`, so seeking in the player works.
- After payment the buyer gets the files and a generated PDF license in the chat; admins get a sale report.
- Deployed with systemd behind Nginx. Notes from running it, including the Telegram 409 conflict, are in `docs/ops`.

</details>

<br>

<a href="https://github.com/systemfailur3/library-desk">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-library-desk-dark.png">
  <img src="assets/card-library-desk-light.png" alt="Library Desk: loans with a fair reservation queue" width="100%">
</picture>
</a>

<details>
<summary><b>How Library Desk works</b> · the last copy problem</summary>
<br>

- Checking "is a copy free?" and then writing the loan in a second query lets two readers take the same last copy. The loan is one guarded statement: `UPDATE … WHERE copies_available > 0`, then the row count decides.
- When a copy comes back and people are waiting, it is held for the first reader in line instead of going to whoever clicks first.
- JSON API, an admin CLI (`flask mark-overdue` and friends), Docker image, CI on Python 3.11–3.13, 47 tests.

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="Activity: commits in the last 12 months, public projects, last commit, recent commits and languages. Updated daily." width="100%">
</picture>

What I build next is on the [roadmap](https://github.com/users/systemfailur3/projects/2).

<br>

### Contact

Got a question, a job, or a bug that won't go away? **[Open a ticket](https://github.com/systemfailur3/systemfailur3/issues/new?template=say-hi.yml)** and I'll pick it up, or write to ivan.sazoniuk@gmail.com.


<a href="mailto:ivan.sazoniuk@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-ivan.sazoniuk%40gmail.com-1a7f64?style=for-the-badge&logo=gmail&logoColor=white"></a>
<a href="https://www.linkedin.com/in/systemfailur3"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-systemfailur3-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white"></a>
