# Contributing

Thank you for your interest in contributing to the AI Agent Skills Library.

## How to Contribute

1. Fork the repository.
2. Create a branch for your change.
3. Make your changes.
4. Run the validation script.
5. Open a pull request with a clear description.

## Skill Submission Requirements

A new skill must:

- Live in its own directory: `skills/<skill-name>/`.
- Contain a `SKILL.md` file.
- Include a name and a description.
- Contain non-empty instructions.
- Use a lowercase, hyphenated directory name.
- Not duplicate an existing skill's purpose.

## Metadata Requirements

Where frontmatter is used, include at minimum:

- `name`
- `description`

Keep descriptions concise and accurate. Do not make unsupported claims.

## Testing Expectations

Before submitting, run:

```bash
python scripts/validate-skills.py
```

The change must not introduce new errors. Warnings should be addressed when practical.

## Naming Conventions

- Use lowercase letters and hyphens.
- Avoid spaces and underscores.
- Prefer descriptive, specific names.

## Review Process

Pull requests are reviewed for:

- Correctness of instructions.
- Clarity and usefulness.
- Consistency with existing skills.
- Validation passing.
- License compatibility.

## Code of Conduct

By participating, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
