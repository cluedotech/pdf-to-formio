# Contributing to PDF to Form.io Converter

Thank you for your interest in contributing! Here are some guidelines to help you get started.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/pdf-to-formio.git`
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test your changes
6. Commit: `git commit -m "Add your feature"`
7. Push: `git push origin feature/your-feature-name`
8. Open a Pull Request

## Development Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add comments for complex logic
- Keep functions focused and small

## Testing

Before submitting a PR:
1. Test with various PDF forms
2. Verify JSON output is valid
3. Check error handling works correctly

## Reporting Issues

When reporting issues, please include:
- Python version
- AWS region
- Error messages
- Sample PDF (if possible)

## Feature Requests

We welcome feature requests! Please open an issue describing:
- The feature you'd like
- Why it would be useful
- Any implementation ideas

## Questions?

Feel free to open an issue for any questions or discussions.
