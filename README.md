# Lab 6 starter kit

Start with the two-page student handout. Students operate this prepared service. Do not change source code, Dockerfile, Compose, or workflow files.

## What this service represents

This is a small Talabat-inspired cancellation probe. Each POST /cancel represents a new sample request. It returns Cancelled in healthy mode. It has no user accounts, order database, persistence, access rules, or complete cancellation state machine. It is a vehicle for learning containers, CI/CD, and basic observability. It does not implement your own SaaS project.

## Before class

One team computer needs a working Docker installation with Docker Compose, a web browser, and access to Docker Hub. Open Docker Desktop before the lab if that is your Docker installation. Installation and operating-system setup should be complete before class. Windows may require WSL 2 and a restart. The instructor must provide a prepared GitHub repository with Actions enabled and write access for the team, or a template repository from which each team can create its own copy. Check your institution's tool access and account rules.

## Start locally

Extract this kit. Open a terminal in the folder containing compose.yaml. On Windows, use Open in Terminal from that folder. On macOS, type `cd ` in Terminal, drag the extracted folder into the window, then press Enter.

Run these prepared commands one at a time:

```text
docker compose version
docker compose up --build -d
docker compose ps
docker compose images
```

Open http://localhost:8080. The first build needs internet access. If port 8080 is already in use, ask the instructor to resolve the conflict. Do not stop unrelated containers.

`up --build -d` builds a local image and starts its container in the background. `ps` shows container state. `images` shows image identity. This locally built image is separate from the image built by GitHub Actions, even when both use the same source.

## Use the service

Select Healthy, then Reset measurements, then Send 20 requests. Record requests, errors, error_percent, and p95_ms. Repeat after selecting Inject errors. Repeat after selecting Inject delay. Reset before each window. A batch takes about seven seconds in delay mode. Do not press other controls while a batch runs.

Metrics measure only /cancel requests at the server. The health page and dashboard reads do not enter the counts. p95 uses the nearest-rank method over the current window. Twenty requests are a teaching sample, not production performance evidence. Every request in error mode fails by design. Delay mode adds about 350 ms per request by design.

```text
docker compose logs --tail 100 demo
docker compose stop
docker compose start
docker compose down
```

`logs` displays request events. Match a request ID to the dashboard. `stop` stops the process while retaining the container. `start` starts that container again. The in-memory counters and fault mode reset when the process restarts. `down` removes the Compose containers and network. It does not remove the built image by default. This demo has no volume or saved orders.

## Use GitHub Actions

Open your team's prepared repository. Select Actions, then Lab 6 CI and deployment, then Run workflow. Select the default branch and variant healthy. Run it. Open the run and inspect Build candidate image, Test candidate image, and Deploy same image to temporary staging.

Download the lab6-evidence artifact at the bottom of the run. Compare image-id.txt and deployed-image-id.txt. Their values must match. Read test-report.txt and smoke-report.txt. The ID is a local Docker image ID, not a registry manifest digest.

Run the workflow again with variant broken. The prepared build intentionally returns an error for cancellation. Test candidate image must fail. The deployment step must be skipped. Read the failing assertion. Do not disable or edit the test.

This workflow is also triggered by a source push. Manual runs let students inspect the same checks without making code changes. The deployment is a real container start on a temporary GitHub runner. It is a teaching example of a delivery gate, not a public or persistent production deployment. Cleanup removes the service. There is no production URL.

## Troubleshooting

- Docker command missing or daemon unavailable: finish the instructor's pre-class setup.
- Run workflow missing: check the workflow exists on the default branch, Actions is enabled, and your account has write access.
- Build fails while downloading a base image: distinguish an infrastructure problem from the planned cancellation-test failure. Record the actual error and retry after access is restored.
- Artifact unavailable: wait for the run to finish. Artifacts expire after seven days. Save evidence while available.
- No Docker access on your machine: operate on a team computer or an instructor-provided Docker host. Record who performed each action. Do not claim unobserved steps passed.

## Reference documentation

https://docs.docker.com/reference/cli/docker/compose/up/
https://docs.docker.com/reference/cli/docker/compose/logs/
https://docs.docker.com/reference/cli/docker/compose/down/
https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow
https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts
