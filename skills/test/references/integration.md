# Integration checks

Choose a real boundary such as a handler calling storage. Identify which parts
are real and which are simulated. Use isolated temporary data or a disposable
test database. Verify the target is safe before setup. Build repeatable fixtures,
exercise success and failure, then assert externally visible state including
rollback, retries or concurrent behavior when required. Clean up only owned
fixtures even on failure. Run the suite and record prerequisites, commands and
observations. A mocked boundary cannot verify that integration.
