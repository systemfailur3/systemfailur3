<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/about-dark.svg">
  <img src="assets/about-light.svg" alt="Ivan Sazoniuk, technical application support. Europe, open to remote. English C1, German B1." width="100%">
</picture>

I work where software meets the people using it: reproduce the bug, read the logs, find the cause,
write it down so it doesn't happen twice.

## Projects

Each one started from a real problem. The READMEs explain the bug that taught me the most.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/systemfailur3/ally"><img src="https://raw.githubusercontent.com/systemfailur3/ally/main/docs/chat.png" alt="Ally"></a>
      <h3><a href="https://github.com/systemfailur3/ally">Ally</a> <sub>desktop assistant</sub></h3>
      <b>Problem:</b> one model goes down and the assistant goes down with it. And "localhost only" was not private: any open website could talk to it.<br>
      <b>Solution:</b> per-message routing with failover and growing cooldowns; origin allow-list + per-install token; keys in the OS keychain.<br>
      <sub>Electron · React · FastAPI · WebSocket · Ollama · 35 tests</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/systemfailur3/octovision"><img src="https://raw.githubusercontent.com/systemfailur3/octovision/main/docs/demo.gif" alt="OctoVision"></a>
      <h3><a href="https://github.com/systemfailur3/octovision">OctoVision</a> <sub>UI automation by pixels</sub></h3>
      <b>Problem:</b> automate an app with no API and no access to its code. The bot "succeeded" while clicking a dark overlay.<br>
      <b>Solution:</b> OpenCV template matching with a brightness guard, popup recovery, flows as JSON, a <code>check</code> command that shows what it sees.<br>
      <sub>Python · OpenCV · Playwright · 17 tests</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/systemfailur3/kennylab"><img src="https://raw.githubusercontent.com/systemfailur3/kennylab/main/docs/screenshots/shop.png" alt="KENNYLAB" width="48%"> <img src="https://raw.githubusercontent.com/systemfailur3/kennylab/main/docs/screenshots/license.png" alt="KENNYLAB licenses" width="48%"></a>
      <h3><a href="https://github.com/systemfailur3/kennylab">KENNYLAB</a> <sub>shop inside Telegram</sub></h3>
      <b>Problem:</b> sell beats where the buyers already are, pay in crypto, deliver files and a license without manual work.<br>
      <b>Solution:</b> bot + Mini App + FastAPI; prices from the server, signed webhooks, each order delivered exactly once.<br>
      <sub>FastAPI · python-telegram-bot · SQLite · Nginx</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/systemfailur3/library-desk"><img src="https://raw.githubusercontent.com/systemfailur3/library-desk/main/docs/screenshots/catalogue.png" alt="Library Desk"></a>
      <h3><a href="https://github.com/systemfailur3/library-desk">Library Desk</a> <sub>loans and reservations</sub></h3>
      <b>Problem:</b> two readers must never get the last copy, and the queue has to be fair.<br>
      <b>Solution:</b> one guarded SQL update instead of check-then-write, a first-come queue that hands a returned copy to the next reader, JSON API and CLI.<br>
      <sub>Flask · SQLAlchemy · Docker · GitHub Actions · 47 tests</sub>
    </td>
  </tr>
</table>

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="Recent commits and languages, updated daily" width="100%">
</picture>

What I build next is on the [roadmap](https://github.com/users/systemfailur3/projects/2).

## Contact

<a href="mailto:ivan.sazoniuk@gmail.com"><img alt="Email" src="https://img.shields.io/badge/ivan.sazoniuk%40gmail.com-1a7f64?style=for-the-badge&logo=gmail&logoColor=white"></a>
<a href="https://www.linkedin.com/in/systemfailur3"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-systemfailur3-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white"></a>

ivan.sazoniuk@gmail.com · Europe, open to remote
