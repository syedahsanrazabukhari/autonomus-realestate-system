---
id: 001
title: Configuring Vercel Services
stage: green
date: 2026-12-09
surface: agent
model: Copilot SDK
feature: vercel-services
branch: main
user: "@syedahsanrazabukhari"
command: Configure repository for Vercel multi-service deployment
labels: [vercel, deployment, services, routing]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - vercel.json
  - luxehomes-frontend/src/services/api.ts
  - luxehomes-frontend/src/components/chatbot/VoiceWidget.tsx
  - luxehomes-frontend/README.md
  - luxehomes-backend/README.md
tests:
  - npm --prefix luxehomes-frontend run build (passed)
  - WebSocket URL generation check with same-origin and configured API bases (passed)
  - vercel.json JSON parsing (passed)
---

## Prompt

Configure this repository to deploy on Vercel as a project with multiple services.

Here is a suggested `vercel.json` to add to the repo root directory, auto-detected from the repository layout. Treat this as a starting point, not a finished answer:

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "services": {
    "luxehomes-backend": {
      "root": "luxehomes-backend",
      "framework": "fastapi"
    },
    "luxehomes-frontend": {
      "root": "luxehomes-frontend",
      "framework": "nextjs"
    }
  },
  "rewrites": []
}
```

## How Vercel services work

Services let one repository deploy multiple backends and frontends as a single Vercel project, with shared routing, environment variables, and one domain. Each service is built independently, and at request time Vercel routes to a service based on the top-level rewrites.

- Define each service under the top-level `services` key. A service's `root` is its directory relative to the directory containing `vercel.json`; `framework`, `runtime`, `entrypoint`, and `buildCommand` are set per service.
- A service is **internal by default** and receives no public traffic. It is only reachable from the internet if a top-level rewrite targets it, using the object form: `{ "source": "/api/(.*)", "destination": { "service": "my_backend" } }`.
- Order rewrites from the most specific path to the least; a catch-all `/(.*)` should come last.
- In services mode, build and runtime keys (`functions`, `installCommand`, `buildCommand`, `devCommand`, `ignoreCommand`, `outputDirectory`, `framework`) are not valid at the top level and must move into the service they belong to. Public routing keys stay at the top level.
- `vercel dev` runs all services together locally and injects binding variables. Use this command for testing.

Docs: https://vercel.com/docs/services

## What I need you to do

1. **Add bindings for internal services.** Any service that calls another service should use a binding, declared on the *calling* service. A binding injects the target's internal URL into the calling service — it does not make the target public. Each entry looks like:

   ```json
   "bindings": [
     { "type": "service", "service": "inventory", "format": "url", "env": "INVENTORY_URL" }
   ]
   ```

   All four fields are required: `type` is always `"service"`, `service` is the target's name in `services`, `format` is always `"url"`, and `env` is the variable Vercel injects the target's base URL into. Do not set that variable yourself.

2. **Update the application code to match the routing and bindings.** Read the code to find where services currently call each other — hardcoded hostnames, localhost ports, internal base URLs, service-discovery config, docker-compose hostnames — and change them to read the bound variable, e.g. `await fetch(new URL('items/123', process.env.INVENTORY_URL))`. Also reconcile the code with the public paths: if a service is mounted under a path prefix, make sure its routes and any client-side URLs agree with it. Bindings resolve at runtime in functions only — not during builds, and not in middleware.

3. **Confirm the details with me before you finish.** The service names, the public rewrites, and the bindings in the snippet above are inferred and may be wrong. Show me the final `vercel.json` and explicitly ask me to confirm:
   - the **name** of each service,
   - which services should be **public** and on what path, and which should stay internal,
   - the **bindings** you added, i.e. which service calls which.

   Ask about anything you had to guess rather than assuming it.

## Docs/OpenAPI follow-up

The user confirmed the service names `luxehomes-backend` and `luxehomes-frontend`, accepted backend public routes `/api/*` and `/health` with the frontend as the catch-all, and confirmed no service binding is needed because calls originate in browser code. After clarifying an initially ambiguous response, the user chose to keep `/docs` and `/openapi.json` unexposed.

## Response snapshot

The Vercel config defines the FastAPI backend (`main:app`) and Next.js frontend, rewrites `/api/*` and `/health` to the backend, then sends remaining paths to the frontend. No service binding was added. The user confirmed these names and routes and chose to keep API docs/OpenAPI unexposed. Frontend build, JSON parsing, and generated WebSocket URL checks passed.

## Outcome

- ✅ Impact: Vercel multi-service routing and frontend API/WebSocket URLs aligned with the confirmed public paths.
- 🧪 Tests: Frontend production build, JSON parsing, and WebSocket URL generation passed.
- 📁 Files: Vercel configuration, frontend API/voice URL handling, and deployment documentation.
- 🔁 Next prompts: Set Vercel environment variables and deploy/verify in the Vercel dashboard.
- 🧠 Reflection: Browser-to-backend calls use public rewrites, so an internal service binding is not applicable.

## Evaluation notes (flywheel)

- Failure modes observed: Initial standalone WebSocket URL check was malformed by PowerShell escaping; reran using a PowerShell here-string piped to Node successfully.
- Graders run and results (PASS/FAIL): No separate grader run.
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): Validate the routes with `vercel dev` before deployment.
