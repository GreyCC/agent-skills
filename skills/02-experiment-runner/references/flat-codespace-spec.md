# Flat by default, modular when necessary

Preserve a working package, documented commands, interfaces, tests and build conventions. Never move a project solely to satisfy a folder depth guideline. Keep generated artefacts, third-party code, data and run histories separate from source layout decisions.

- In a new small prototype keep the entry point, core operation, evaluation and focused tests easy to find. A single script can be sufficient.
- For several independent components group by responsibility such as data, model, solver, metrics, configs and tests. Add a subpackage when it isolates a stable interface or removes a concrete navigation problem. Explain the benefit in the plan. Avoid both giant utility modules and layers that merely forward arguments.
- Use the existing launcher, package command or a short root entry point. List the working directory and minimal command. Do not invent training entry points for a library or non-learning task.
- Express variants through explicit configuration and shared implementations. Avoid copied scripts per variant. Document defaults, resolved values, units and overrides. Reject incompatible settings early. Support bounded dry runs and seeds where relevant, using equivalent controls in the existing framework.
- Prefer names describing operation and units, focused functions and minimal dependencies. Comment why a non-obvious restriction or conversion is necessary. Keep important state explicit. Keep a regression test for the old baseline.
