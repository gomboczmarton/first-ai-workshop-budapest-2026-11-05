---
name: verify
description: "Build the project and run every deterministic check (format, lint, compile, unit tests, integration tests) with the project's one verify command, then fix failures until it is green. Use after every red→green step, before every commit, and whenever the user asks whether the code works."
---

# Verify

Work is done only when the verify command passes. This skill runs it, reads what failed, and fixes the smallest thing, until it is green.

The commands for this project are in **This project** below. Each stack branch fills them in; if that section still says "not set", you are not on a stack branch: ask the user to check one out first.

## Process

1. **Run the verify command** from the repo root. Don't run a subset to save time: the full command is the definition of done.
2. **Green:** report the command and its last lines (for example "Tests run: 12, Failures: 0", "BUILD SUCCESS"). Stop.
3. **Red:** read the first failure, not the last. Decide which kind it is:
   - format or lint: run the formatter or apply the rule;
   - compile or type error: fix the code;
   - a test you just wrote fails for the expected reason: that's the red step of TDD, so implement;
   - any other test fails: find out why before changing it. Never delete, skip or weaken a test to get green. If you believe a test is wrong, stop and tell the user why.
   - environment (Docker not running, port in use, missing tool): stop and tell the user what to start or install. Don't work around it.
4. **Fix the smallest thing,** then go back to step 1.
5. After three rounds on the same failure without progress, stop and report what you tried.

To see the app running (a manual check, not a replacement for verify), use the start commands below.

## This project

_Not set. Check out a stack branch (`stack/...`)._
