---
what: Rules for where documents go and how they are written
when: you add or change a page in docs/
---

# Rules for Documentation

- Every document belongs to exactly one Diataxis quadrant (tutorial, how-to, reference, explanation) and lives in the matching folder: a whole task taught start to finish in `tutorials/`, steps for a task in `how-to/`, facts to look up in `reference/`, why and how things fit together in `explanation/`.
- Every document should have one clear purpose.
- Every page starts with frontmatter holding `what` (what the page contains) and `when` (completes "Read when ..."). The `llms-txt` hook builds `docs/llms.txt` from them; never edit that file by hand.
- Use relative links between Markdown files.
- Include examples only where they improve understanding.
- Keep diagrams close to the concepts they explain.
- Document commands with expected outcomes.
- Never commit secrets, credentials, or real environment values.
- Update documentation whenever relevant functionality changes.
- Prefer updating existing documentation over creating duplicate documents.
