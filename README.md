# CreatorFlow AI

**An open-source, beginner-friendly toolkit for planning YouTube content.**

CreatorFlow AI helps independent creators turn a video idea into a structured content brief, script outline, title ideas, description draft, and production checklist.

> Status: early MVP. This project currently creates structured planning documents from templates. It does **not** call an AI model or claim to generate verified research. AI-provider integrations may be added in a future release.

## Why this project?

Independent creators often have to move between separate tools for planning, outlining, packaging, and production tracking. CreatorFlow AI brings those early workflow steps into one simple local tool, with editable Markdown output and no paid service required.

## Features

- Create a content brief from a video topic.
- Generate a reusable script outline with hook, sections, and conclusion.
- Draft title and description ideas.
- Create a practical production checklist.
- Save each plan as a Markdown file.
- Run locally with Python's standard library; no API key or external package is required.

## Requirements

- Python 3.9 or newer
- No third-party dependencies

## Quick start

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/creatorflow-ai.git
cd creatorflow-ai
```

Run the planner:

```bash
python -m creatorflow "Why do some countries have higher taxes?"
```

Choose a niche and audience:

```bash
python -m creatorflow "How compound interest works" \
  --audience "beginner investors" \
  --niche "personal finance" \
  --length 8
```

Save the output:

```bash
python -m creatorflow "How cities manage water shortages" --output plans/water-shortages.md
```

On Windows PowerShell, the same commands work on one line. Create the `plans` folder first if it does not exist.

## Example output

See [`examples/sample-plan.md`](examples/sample-plan.md).

## Project structure

```text
creatorflow-ai/
├── creatorflow/
│   ├── __init__.py
│   └── __main__.py
├── examples/
│   └── sample-plan.md
├── tests/
│   └── test_planner.py
├── LICENSE
├── CONTRIBUTING.md
├── pyproject.toml
└── README.md
```

## Roadmap

- [x] Local content brief generator
- [x] Script outline template
- [x] Title and description prompts
- [x] Production checklist
- [x] Markdown export
- [ ] Optional AI-provider integration
- [ ] Research source tracking and fact-checking workflow
- [ ] Web interface
- [ ] Creator feedback and localization support

## Responsible use

CreatorFlow AI is a planning aid, not a source of factual verification. Always verify claims, statistics, quotations, and sources before publishing. Review generated ideas for originality, accuracy, and platform policy compliance.

## Contributing

Issues, bug reports, documentation improvements, and pull requests are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

MIT. See [`LICENSE`](LICENSE).
