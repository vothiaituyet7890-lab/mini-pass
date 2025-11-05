# Mini-pass (Mini Blog PaaS) - Template

This is a demo PaaS template (Flask) prepared to run on **GitHub Codespaces**.

Features:
- Flask web + REST API
- MySQL database
- MailHog for email testing
- File upload (local)
- Hourly backup via backup service

## Quick start (Codespaces)
1. Create a new repository on GitHub and upload this project.
2. Open the repo in **GitHub Codespaces** (Create codespace on main).
3. In Codespaces terminal run:
   ```bash
   docker-compose up
   ```
4. Open forwarded port 5000 for the app and 8025 for MailHog.

## Build & push image to GHCR
Add this repo to GitHub and the workflow will build and push image to `ghcr.io/vothiaituyet7890-lab/mini-pass:latest` on push to main.
