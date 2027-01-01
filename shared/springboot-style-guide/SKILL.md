---
name: springboot-style-guide
description: Apply the user's Java Spring Boot documentation and test-writing conventions. Use when writing or modifying Spring Boot code; do not use for non-Spring Java projects.
---

# Spring Boot Style Guide

Use descriptive variable names where they improve clarity.

For methods other than getters and setters, add a concise documentation header
that explains:

- what the method does;
- its preconditions; and
- its postconditions.

For tests, explain clearly what behavior is being tested. Avoid tests whose
validity depends on surrounding infrastructure data remaining unchanged.
