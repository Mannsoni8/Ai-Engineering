# AI Engineering Roadmap: Basics to Beginner

## Goal

Reach a beginner level where you can build, test, and explain small AI applications. This is a foundation roadmap, not a promise of expert or job-ready skill. Plan roughly 12 to 16 weeks at about 6 to 8 hours each week; go slower whenever needed.

## Phase 0 — Computer and project basics

Learn:
- Files and folders, file extensions, and how to open a terminal.
- What a program, input, output, and error are.
- How to keep project notes and save work in a dedicated folder.
- Basic privacy: use sample or public data; do not put passwords, private messages, or personal documents into experiments.

Checkpoint:
- Create a project folder, a Markdown note, and a small Python file.
- Run a program and find its output.

## Phase 1 — Python foundations

Learn:
- Values, variables, strings, numbers, booleans, lists, dictionaries, and tuples.
- Conditions, loops, functions, imports, and simple modules.
- Reading error messages and using print or a debugger to inspect a problem.
- Files, CSV and JSON, exceptions, and basic type hints.
- Virtual environments and installing a package with pip.

Practice:
- Unit converter, quiz, number guessing game, and a CSV summary.

Checkpoint:
- Write a program with functions that reads a small sample file, checks its input, and prints a useful summary.

## Phase 2 — Developer tools and good habits

Learn:
- Terminal navigation and running a script.
- VS Code basics: open a folder, edit, save, run, and read the terminal.
- Git basics: repository, status, add, commit, and history.
- Clear folder structure, README files, dependencies, and simple tests.
- Keep a known-good copy before major edits; do not store secrets in code.

Checkpoint:
- Put a small Python project under Git and document how to run it.

## Phase 3 — Math and data basics

Learn just enough to understand model behavior:
- Algebra, functions, and reading charts.
- Vectors and matrices as lists of numbers.
- Mean, median, spread, probability, sampling, and correlation.
- Tables, missing values, data types, and simple data cleaning.
- NumPy and pandas for array and table operations; make basic charts.

Checkpoint:
- Explore a small public or made-up dataset and write three observations, including one limitation.

## Phase 4 — Machine learning

Learn:
- Features, labels, examples, training, validation, and test sets.
- Regression, classification, and clustering at a high level.
- Baselines, overfitting, data leakage, and why a model can be wrong.
- Metrics: accuracy, precision, recall, F1, and mean absolute error.
- Use scikit-learn pipelines and keep preprocessing inside the training workflow.

Project:
- Train a simple classifier or regressor on a small public sample dataset. Compare it with a simple baseline.

Checkpoint:
- Explain what the model predicts, how it was evaluated, and where it may fail.

## Phase 5 — Deep learning foundations

Learn:
- Tensors, layers, weights, activations, loss, gradient descent, and epochs.
- The training loop and why validation data matters.
- What neural networks are good at and why they need careful evaluation.
- PyTorch basics: tensors, datasets, models, loss, optimizer, and saving a checkpoint.

Project:
- Train a tiny model on a standard learning dataset, such as handwritten digits, using a tutorial and a small configuration.

Checkpoint:
- Change one setting, record what changed, and explain the result without claiming the model understands like a person.

## Phase 6 — Language models and generative AI

Learn:
- Tokens, context windows, prompts, completions, and sampling.
- The difference between a language model and a complete AI product.
- Structured output, prompt templates, and handling missing or uncertain answers.
- Common failure modes: invented facts, stale information, prompt sensitivity, and uneven performance.

Project:
- Build a small study helper or FAQ prototype using a mock model response first, then a permitted local or approved model if available.

Checkpoint:
- Make the app say when the provided information is insufficient and test that behavior.

## Phase 7 — Retrieval-augmented generation (RAG)

Learn:
- Documents, chunking, embeddings, similarity search, and retrieval.
- How a RAG system finds relevant passages before generating an answer.
- Source citations, no-answer behavior, and retrieval quality.
- Use a tiny set of non-private sample documents.

Project:
- Build a local FAQ helper that returns answer snippets with the document name and relevant passage.

Checkpoint:
- Test questions that are answerable and unanswerable. Confirm the app does not invent a source.

## Phase 8 — Agents and tool use

Learn:
- A tool call is a structured request to a function; it is not magic or inherently safe.
- Use narrow, predictable tools with validated inputs and outputs.
- Use allowlists and ask before actions that change files, send messages, or make purchases.
- Prefer a simple fixed workflow before adding loops or autonomy.

Project:
- Build a planner that calls only harmless local functions, such as a unit converter or calculator.

Checkpoint:
- Test invalid inputs and verify the tool cannot perform actions outside its small allowlist.

## Phase 9 — Evaluation, reliability, and safety

Learn:
- Unit tests, example-based tests, edge cases, and regression tests.
- A small evaluation set and a written rubric.
- Measure factuality, relevance, latency, and failures that matter to the user.
- Protect privacy; avoid collecting or exposing personal data.
- Add clear limits, error handling, logging that avoids secrets, and a way to stop.

Checkpoint:
- Keep a test set of at least 10 examples and record failures as well as successes.

## Phase 10 — Deployment and MLOps basics

Learn:
- A local script versus a simple API and a user interface.
- Configuration, dependencies, versioning, and reproducible runs.
- Basic deployment concepts: build, release, logs, health checks, monitoring, and rollback.
- Keep credentials outside source files; never publish keys or private data.

Project:
- Package one small app so another person can run it locally from a clean setup.

Checkpoint:
- Write setup and troubleshooting steps; test them in a fresh environment if possible.

## Phase 11 — Beginner portfolio

Choose two or three projects and polish them:
1. A Python data summary or classic ML project.
2. A small FAQ or RAG application with source references.
3. A constrained tool-using helper with input validation and tests.

Each project should include:
- A short problem statement and intended user.
- Setup and run instructions.
- A diagram or short description of the data flow.
- A small evaluation table with successes and failures.
- Privacy and limitations notes.
- Screenshots or sample output that contain no private information.

## Suggested milestone review

At the end, you should be able to:
- Write and run basic Python programs.
- Use Git for small changes.
- Prepare a small dataset and train a baseline model.
- Explain model evaluation and common failure modes.
- Build a simple LLM or RAG prototype with a clear no-answer path.
- Add tests and explain privacy, safety, and deployment limits.

If any item is difficult, revisit the earlier phase and build a smaller example. Understanding the basics is more valuable than rushing to advanced frameworks.
