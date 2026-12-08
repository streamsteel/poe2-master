# Security Policy

## Reporting a vulnerability

If you find a security problem in this repository (for example a script
that leaks credentials, or instructions that expose a session token),
**do not open a public issue**. Report it privately to the maintainers
(for example by a private message or a draft pull request marked
"SECURITY - private"), and allow time for a fix before any disclosure.

## What this project will never ask for

- **No POESESSID, no session cookies, no account passwords.** This
  project never asks users for account credentials of any kind. Skills
  use only public links (poe.ninja character links, pobb.in, WeGame
  share links) and public APIs. If a skill or script asks you to paste
  a session cookie, stop and report it as a security issue.
- **No personal data.** Do not submit account names, chat logs, or
  personal information in issues or pull requests. This project is a
  generic tool for all players and contains no personal data.

## What this project will never teach

- Duplication, infinite farming, terrain clipping, or any other
  exploitation of real in-game bugs. The REA skill (`poe2-rea-outlier`)
  predicts *numeric* outliers from client data and verifies them after
  launch; it does not teach bug exploitation, and anything that would
  need a server-side bug to work is out of scope.
- Copying GPL-3.0 code into this MIT project. Ideas may be borrowed
  with credit; code may not be copied.

## Scope

This policy covers the code and documentation in this repository only.
It does not cover the game itself, poe.ninja, or any third-party tool
listed in Acknowledgments; report problems in those projects to their
own maintainers.
