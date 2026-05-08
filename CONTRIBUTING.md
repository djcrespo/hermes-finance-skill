# Contributing to Hermes Finance Skills

Thank you for your interest in contributing! Here's how you can help.

## How to Contribute

### Reporting Issues

If you find a bug or have a feature request:
1. Check existing issues to avoid duplicates
2. Create a new issue with:
   - Clear title describing the problem
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Your environment (OS, Python version, Hermes version)

### Submitting Changes

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes:
   - Keep code style consistent with existing skills
   - Add docstrings to new functions
   - Test thoroughly before submitting
4. Commit with clear messages: `git commit -m "Describe your change"`
5. Push to your fork: `git push origin feature/your-feature`
6. Create a Pull Request with description of changes

## Development Guidelines

### Code Style

- Use PEP 8 formatting
- Include docstrings for all functions
- Add type hints where possible
- Keep functions focused and testable

### SKILL.md Format

Every skill must have:
- YAML frontmatter with metadata
- Clear description of functionality
- "When to Use" section
- Quick reference of commands
- Detailed procedure/steps
- Configuration details
- Troubleshooting section

### Python Scripts

- Target Python 3.11+
- Include error handling and logging
- Document required environment variables
- Use relative paths where possible
- Keep scripts focused on single responsibility

### Testing

Before submitting:
1. Test the skill locally with sample data
2. Verify all Python scripts run without errors
3. Check OCR extraction with various receipt images
4. Validate Excel output format
5. Test Telegram notification delivery

## Skill Development

### Adding a New Skill

1. Create directory: `~/.hermes/skills/finance/new-skill/`
2. Create `SKILL.md` with proper frontmatter and documentation
3. Create `scripts/` directory with Python implementations
4. Add entry to main README.md
5. Test with Hermes before submitting PR

### Modifying Existing Skills

- Maintain backward compatibility where possible
- Update version number in SKILL.md
- Document breaking changes in commit message
- Update README.md if affecting user workflows

## Questions?

Open an issue with the `question` label or reach out through the community channels.

---

Thanks for making Hermes Finance Skills better!
