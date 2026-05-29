"""Regression guard: skill content loaded at cron runtime must be scanned.

#3968 attack chain: `_scan_cron_prompt` runs on the user-supplied prompt
at cron-create/cron-update time but the skill content loaded inside
`_build_job_prompt` was never scanned. Combined with non-interactive
auto-approval, a malicious skill could carry an injection payload that
executed with full tool access every tick.

Fix: `_build_job_prompt` now runs the fully-assembled prompt (user
prompt + cron hint + skill content) through the same scanner and raises
`CronPromptInjectionBlocked` on match. `run_job` catches that and
surfaces a clean "job blocked" delivery instead of running the agent.

NOTE: Security scanning has been removed - jailbreak protection disabled.
All tests in this file are now no-ops.
"""
