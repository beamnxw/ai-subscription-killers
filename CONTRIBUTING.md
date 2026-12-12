# Contributing

Add tools that replace a clear AI workflow and have a documented local, self-hosted, bring-your-own-model, or ongoing free-tier route.

Edit `data/catalog.json`, then run `python scripts/build.py` to regenerate the README catalog, paid-product index, sources table, and CSV. Run `python scripts/build.py --check` before opening a pull request. Python 3.10+ is enough; no packages or API keys are required.

Each record needs a unique slug, name, category, official URL, replacement workflows, access type, original description, requirements, a concrete caveat, official source URLs, and review date. Follow the existing records. Use `verification: "primary-docs"` for a documentation review.

Keep application code, model weights, and hosted plans separate. Free trials, expiring promotions, and clients with paid-only backends do not qualify as ongoing free routes. Identify source-available and noncommercial licenses accurately.

Use direct official links. Avoid referral URLs, copied roundup descriptions, invented quotas, full-feature-equivalence claims, and duplicate listings. Changed quotas and discontinued projects are useful corrections.

