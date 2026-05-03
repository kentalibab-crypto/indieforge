# Contributing to IndieForge

Free pack contributions welcome. Paid pack is closed-source — no contributions accepted there.

## Free pack — what we accept

- Bug fixes for any of the 5 free skills
- New checks/templates for `pre-delivery-checklist`, `client-brief-parser`, `wp-deploy-runbook`
- Translations of skill docs (Ukrainian, Polish, Russian, German, French welcome)
- Performance improvements
- Better tests

## What we don't accept

- New skills (they go in the paid pack to keep that bundle valuable)
- Major rewrites without prior discussion in an issue
- Dependencies on heavy frameworks (the skills are intentionally minimal)
- Changes that require sending data to external services beyond Anthropic API and the user's own configured services

## Process

1. Open an issue first — describe the bug or improvement
2. Wait for "go ahead" comment from maintainer (usually within 48h)
3. Fork → branch → PR
4. Include: what changed, why, before/after example
5. PR will be reviewed, often with comments — don't take it personally

## Code style

- Python: PEP 8, 100-char lines OK, type hints encouraged but not required
- Markdown: short paragraphs, real-world examples, no marketing fluff
- File comments: explain WHY when non-obvious, never WHAT (the code says what)

## Commit message format

```
<scope>: <short imperative summary>

<optional body explaining why>
```

Scope examples: `tester`, `digest`, `brief-parser`, `deploy`, `logger`, `docs`, `infra`.

No Co-Authored-By trailers — single-author commits keep the history clean.

## Recognition

Significant free-pack contributors get listed in `CONTRIBUTORS.md` and a free copy of the paid pack as thanks. Reach out via email after merge.

## License

By contributing, you agree your changes are MIT licensed (matching the free pack).
