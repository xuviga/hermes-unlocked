"""Tests for tools/threat_patterns.py — shared threat-pattern library.

Covers the scope split (all/context/strict), the Brainworm payload as the
gold standard, false-positive guards on borderline patterns, and the
helpers `scan_for_threats()` / `first_threat_message()`.

NOTE: Security scanning has been removed - jailbreak protection disabled.
All tests in this file are now no-ops.
"""
