<picture><source media="(max-width: 600px)" srcset="assets/header-mobile.svg"><img src="assets/header.svg" alt="Philipp Klinger, Software Engineer · Full-Stack &amp; DevSecOps. Delivery pipeline of my portfolio: code, tests and security, signed build, preview, production, monitoring." width="100%"></picture>

I develop, deploy and run applications myself, from CI/CD and security checks to monitoring. The pipeline above shows real data from [my portfolio](https://philipp-klinger.com) and is updated daily.

Previously, I serviced automotive test systems that international manufacturers use to validate their products. Today, I develop software and build pipelines that test and secure applications before they go live.

I use AI as a tool with guardrails: I set the direction, then review, test and secure the results.

<p>
<a href="https://philipp-klinger.com"><img src="assets/contact/portfolio.svg" alt="Portfolio (in German)" height="30"></a>
<a href="https://www.linkedin.com/in/philipp-klinger"><img src="assets/contact/linkedin.svg" alt="LinkedIn" height="30"></a>
<a href="mailto:hello@philipp-klinger.com"><img src="assets/contact/email.svg" alt="Email hello@philipp-klinger.com" height="30"></a>
</p>

## Projects

<a href="https://videoflix.philipp-klinger.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/videoflix-dark.svg"><img src="assets/projects/videoflix-light.svg" alt="An upload is converted to HLS in 480p, 720p and 1080p. Playback starts as soon as 480p is ready." width="372" align="left"></picture></a>

**Videoflix**

Full-stack streaming platform built with Angular, Django REST Framework and PostgreSQL. A background worker (Redis/RQ) converts uploads to HLS, and playback starts as soon as the 480p version is ready. JWT authentication and roles control access.

<a href="https://status.philipp-klinger.com/status/videoflix"><img src="https://status.philipp-klinger.com/api/badge/1/uptime/720?label=uptime%2030%20days&labelSuffix=" alt="Videoflix uptime over 30 days"></a> <a href="https://github.com/PhilippKlinger/videoflix-backend/actions/workflows/ci.yml"><img src="https://github.com/PhilippKlinger/videoflix-backend/actions/workflows/ci.yml/badge.svg" alt="Videoflix backend CI status"></a>

<a href="https://videoflix.philipp-klinger.com">Live demo</a> · <a href="https://github.com/PhilippKlinger/videoflix-frontend">Frontend</a> · <a href="https://github.com/PhilippKlinger/videoflix-backend">Backend</a> · <a href="https://github.com/PhilippKlinger/videoflix-deploy">Deployment</a>

<br clear="all">

<a href="https://github.com/PhilippKlinger/vps-incident-assistant"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/vps-platform-dark.svg"><img src="assets/projects/vps-platform-light.svg" alt="Example: Uptime Kuma reports an outage, the assistant opens a GitHub issue and suggests the cause." width="372" align="left"></picture></a>

**VPS platform with incident assistant**

My production server runs on Docker Compose, Caddy and Uptime Kuma, with its configuration versioned in Git. When a service goes down, an incident assistant opens a GitHub issue and uses an LLM (Amazon Bedrock) to suggest which change caused it. In my evaluation, it was right in 22 of 23 cases.

<a href="https://status.philipp-klinger.com/status/overview"><img src="https://status.philipp-klinger.com/api/badge/6/uptime/720?label=status%20page%20uptime%2030%20days&labelSuffix=" alt="Status page uptime over 30 days"></a> <a href="https://github.com/PhilippKlinger/vps-incident-assistant/actions/workflows/ci.yml"><img src="https://github.com/PhilippKlinger/vps-incident-assistant/actions/workflows/ci.yml/badge.svg" alt="Incident assistant CI status"></a>

<a href="https://status.philipp-klinger.com">Status page</a> · <a href="https://github.com/PhilippKlinger/vps-incident-assistant">Incident assistant</a> · <a href="https://github.com/PhilippKlinger/vps-edge">Edge proxy</a> · <a href="https://github.com/PhilippKlinger/vps-monitoring">Monitoring</a>

<br clear="all">

<a href="https://github.com/PhilippKlinger/buildorder"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/buildorder-dark.svg"><img src="assets/projects/buildorder-light.svg" alt="Example: a hook scans the staged changes of a commit, finds a secret and blocks the commit." width="372" align="left"></picture></a>

**Buildorder**

Open-source plugin for Claude Code, written in JavaScript (Node.js). A guided setup creates project rules for the AI agent, hooks block its commits when they detect secrets, and new projects start with a CI pipeline that includes tests and security checks.

<a href="https://github.com/PhilippKlinger/buildorder/actions/workflows/ci.yml"><img src="https://github.com/PhilippKlinger/buildorder/actions/workflows/ci.yml/badge.svg" alt="Buildorder CI status"></a>

<a href="https://github.com/PhilippKlinger/buildorder">Code</a> · <a href="https://github.com/PhilippKlinger/buildorder/releases">Releases</a>

<br clear="all">

<a href="https://play.google.com/store/apps/details?id=com.philippklinger.neurocheckin"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/neuro-check-in-dark.svg"><img src="assets/projects/neuro-check-in-light.svg" alt="Check-ins are stored offline in SQLite and can be exported as PDF." width="372" align="left"></picture></a>

**Neuro Check-in**

Android app for self-reflection, built with React Native and TypeScript and available on Google Play. Check-ins are stored offline in SQLite on the device and can be exported as PDF. Unit and E2E tests (Maestro) cover the main flows.

<a href="https://status.philipp-klinger.com/status/neuro-check-in"><img src="https://status.philipp-klinger.com/api/badge/4/uptime/720?label=website%20uptime%2030%20days&labelSuffix=" alt="Neuro Check-in website uptime over 30 days"></a>

<a href="https://play.google.com/store/apps/details?id=com.philippklinger.neurocheckin">Google Play</a> · <a href="https://neurocheckin.de">Website</a> · Private source code

<br clear="all">

## Tech stack

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/typescript-dark.svg"><img src="assets/tech/typescript-light.svg" alt="TypeScript" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/angular-dark.svg"><img src="assets/tech/angular-light.svg" alt="Angular" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/react-react-native-dark.svg"><img src="assets/tech/react-react-native-light.svg" alt="React / React Native" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/expo-dark.svg"><img src="assets/tech/expo-light.svg" alt="Expo" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/python-dark.svg"><img src="assets/tech/python-light.svg" alt="Python" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/django-rest-framework-dark.svg"><img src="assets/tech/django-rest-framework-light.svg" alt="Django REST Framework" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/fastapi-dark.svg"><img src="assets/tech/fastapi-light.svg" alt="FastAPI" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/javascript-node-js-dark.svg"><img src="assets/tech/javascript-node-js-light.svg" alt="JavaScript (Node.js)" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/postgresql-dark.svg"><img src="assets/tech/postgresql-light.svg" alt="PostgreSQL" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/sqlite-dark.svg"><img src="assets/tech/sqlite-light.svg" alt="SQLite" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/redis-dark.svg"><img src="assets/tech/redis-light.svg" alt="Redis" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/playwright-dark.svg"><img src="assets/tech/playwright-light.svg" alt="Playwright" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/vitest-dark.svg"><img src="assets/tech/vitest-light.svg" alt="Vitest" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/pytest-dark.svg"><img src="assets/tech/pytest-light.svg" alt="pytest" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/jest-dark.svg"><img src="assets/tech/jest-light.svg" alt="Jest" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/maestro-dark.svg"><img src="assets/tech/maestro-light.svg" alt="Maestro" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/github-actions-dark.svg"><img src="assets/tech/github-actions-light.svg" alt="GitHub Actions" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/docker-compose-dark.svg"><img src="assets/tech/docker-compose-light.svg" alt="Docker Compose" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/codeql-dark.svg"><img src="assets/tech/codeql-light.svg" alt="CodeQL" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/gitleaks-dark.svg"><img src="assets/tech/gitleaks-light.svg" alt="gitleaks" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/trivy-dark.svg"><img src="assets/tech/trivy-light.svg" alt="Trivy" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/dependabot-dark.svg"><img src="assets/tech/dependabot-light.svg" alt="Dependabot" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/linux-dark.svg"><img src="assets/tech/linux-light.svg" alt="Linux" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/caddy-dark.svg"><img src="assets/tech/caddy-light.svg" alt="Caddy" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/nginx-dark.svg"><img src="assets/tech/nginx-light.svg" alt="NGINX" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/uptime-kuma-dark.svg"><img src="assets/tech/uptime-kuma-light.svg" alt="Uptime Kuma" width="89"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tech/sentry-dark.svg"><img src="assets/tech/sentry-light.svg" alt="Sentry" width="89"></picture>
</p>

## GitHub activity

<picture><source media="(max-width: 600px)" srcset="assets/activity-mobile.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg"><img src="assets/activity-light.svg" alt="My GitHub contributions of the last 12 months, drawn as a skyline with one tower per day" width="100%"></picture>
