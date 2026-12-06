# Instructor setup and answer guide

## Purpose and boundaries

This 120-minute lab follows Lecture 6. Students execute prepared commands, use browser controls, inspect evidence, and make release decisions. They write no application or pipeline code. The lab uses a common sample service so teams can participate before their own projects have working implementations. Their Linear submission distinguishes sample observations from proposed project work.

The handout is two pages. Distribute it with this kit and a working repository link. No repository has been created or published for you. Complete setup before class.

## Prepare the repository

1. Create an empty GitHub repository under your teaching account or organization. Add this kit's contents at the repository root, including the hidden .github folder. Use GitHub Desktop or git to preserve that folder. Do not upload the ZIP as a single file.
2. Commit the files to the default branch. Enable Actions if your account or organization requires it. The workflow uses GitHub-hosted Ubuntu runners, Docker, checkout@v4, and upload-artifact@v4. Organization policies may require approved or pinned action revisions. Apply those policies before class.
3. Make the repository a template and let each team create its own copy, or provide separate team repositories with write access. Confirm that each team can select Actions > Lab 6 CI and deployment > Run workflow.
4. Run the healthy and broken variants. Healthy must pass and reach temporary staging. Broken must fail at the cancellation assertion and skip deployment. Save both run URLs as fallback examples. Verify workflow minutes and artifact storage are available.
5. On each supported classroom platform, run the README startup commands. Confirm that the page, fault buttons, and logs work. Test stop/start and cleanup. The base image is multi-platform. It is intentionally a mutable version tag for a beginner build, so record the resulting image ID. For a fixed cohort, you may pin a verified multi-platform base digest before distribution.

## Expected results

- Healthy window: 20 cancellation requests, zero injected errors. Actual duration depends on the machine.
- Error window: 20 requests and 20 errors, so error_percent is 100. /health still returns 200 because the process is running. A healthy process is not proof of a healthy user operation.
- Delay window: 20 requests, zero injected errors, p95 near or above 350 ms. An error-rate-only alert misses this problem.
- Logs and dashboard events share request_id, build, status, mode, cause, and duration_ms. Students should match one event rather than paste an entire log.
- Stop/start retains the container identity but restarts the process. Counters reset. The image remains the same.
- Healthy Actions run: build and tests pass. Image ID in the release evidence matches the staging container's image ID. The subsequent smoke check passes.
- Broken Actions run: health passes, cancellation probe fails, and the deployment step is skipped. This is an intentional prepared fault selected by workflow input, not a student code change.

The prepared tests cover process health, one happy-path probe, and request measurement. They do not test the full SaaS contract, access control, races, retries, persistence, or scale. Credit students who state these limits.

## Suggested grading out of 10

- 2 points: image/container distinction and observed stop/start behavior.
- 2 points: both workflow runs, exact failed check, skipped deployment, and image identity comparison.
- 3 points: three measured windows, correct error-rate calculation, request-ID correlation, and recovery evidence.
- 2 points: project-specific requirement mapping, proposed test, useful signal, and recovery owner in Linear.
- 1 point: traceable evidence, explicit limits, and cleanup.

Require observed values, not screenshots alone. For a blocked setup, grade the recorded cause and observed instructor/team run evidence without presenting it as the student's own execution. A simulated or proposed check must remain marked Not run.

## Verification of this delivered kit

Host-level HTTP checks cover healthy behavior, injected errors, delay metrics, request correlation, reset, and restart. The supplied test script is checked against healthy and deliberately broken builds using the corresponding environment settings. Docker and GitHub Actions require the instructor preflight above; neither was available for end-to-end execution in the authoring environment. See VALIDATION.txt for actual checks performed.
