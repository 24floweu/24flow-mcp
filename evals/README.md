# Evals

Repo-level behaviour cases for the 24Flow plugin. They stay outside `plugins/24flow/` so the installed plugin does not ship test files.

The old folders `evals/factory`, `evals/planning`, `evals/checklist` and `evals/core` were empty placeholders for the four-plugin layout. There is now one plugin, so the cases sit directly under `evals/`.

This plugin ships no Salesforce connector. Data questions should say the connector is not connected instead of inventing shop-floor numbers. Term questions such as `INBUFFER` can be answered from the skills alone.

`claude plugin eval` only reads an eval directory inside the plugin. To use that command, copy these cases into `plugins/24flow/evals/` for the test run, then remove that folder again before building or submitting the plugin.
