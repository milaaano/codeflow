# End-to-end checks

Use the project's repeatable harness, such as Playwright, for a representative
journey from an external entry point through its visible outcome. Use isolated
test data and a verified development or test target. Include a negative path
where relevant. Prefer accessible locators and observable readiness to sleeps.
Verify persistence after reload or a fresh process if required. Run the authored
journey from a known starting state and record command, environment, assertions,
failures and trace references. Stop only processes started for this run. Report
unavailable prerequisites as unverified.
