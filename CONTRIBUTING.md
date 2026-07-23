# Contributing to Next-Word Prediction (LSTM)

First off, thanks for taking the time to contribute! This project is a portfolio / learning-oriented NLP project, and contributions of all sizes are welcome — from fixing a typo in the docs to improving the model itself.

## How to Contribute

1. **Fork** the repository and create your branch from `main`.
2. **Set up your environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Make your changes.** Please keep pull requests focused on a single concern (one feature/fix per PR).
4. **Test locally** by running `streamlit run app.py` and confirming the app behaves as expected.
5. **Commit** using a clear, descriptive message (see convention below).
6. **Push** to your fork and **open a Pull Request** against `main`.

## Branch Naming

| Type | Pattern | Example |
|---|---|---|
| Feature | `feature/<short-description>` | `feature/top-k-sampling` |
| Bug fix | `fix/<short-description>` | `fix/padding-length-mismatch` |
| Docs | `docs/<short-description>` | `docs/update-readme-badges` |
| Chore | `chore/<short-description>` | `chore/bump-dependencies` |

## Commit Message Convention

This project follows [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <short summary>

feat(app): add temperature-based sampling to prediction
fix(notebook): correct label assignment in sequence generation
docs(readme): add architecture diagram
chore(deps): pin tensorflow version
```

Common types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`.

## Reporting Issues

When filing an issue, please include:
- What you expected to happen vs. what actually happened
- Steps to reproduce (including the exact input text, if relevant to a prediction issue)
- Your environment (OS, Python version, TensorFlow version)

## Code Style

- Follow [PEP 8](https://peps.python.org/pep-0008/) for Python code.
- Prefer clear, descriptive variable names over abbreviations.
- Keep functions small and single-purpose where practical.

## Code of Conduct

This project follows a [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold it.

---

Thank you for helping make this project better! 🙌
