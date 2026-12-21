# Plugin evals

Cases for `claude plugin eval`. They live inside the plugin so Claude Code finds them at `evals/` by default.

This plugin ships no Salesforce connector. Eval runs do not load your personal MCP servers, so data questions should say the connector is not connected instead of inventing shop-floor numbers. Term questions such as `INBUFFER` can be answered from the skills alone.

From the plugin root (`plugins/24flow`):

```
claude plugin eval . --runs 1 --ablation none --no-publish
```

Each run uses your Claude quota. Raise `--runs` to 3 before trusting a score. `--ablation with-without` (the default) also scores a no-plugin baseline.
