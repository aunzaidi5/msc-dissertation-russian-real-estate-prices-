# Contributing to Russian Real Estate Price Prediction

Thank you for your interest in contributing! This guide will help you get started.

## Development Setup

1. **Clone and setup:**
   ```bash
   git clone https://github.com/aunzaidi5/msc-dissertation-russian-real-estate-prices-.git
   cd msc-dissertation-russian-real-estate-prices-
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Explore the codebase:**
   - Read `README.md` for project overview
   - Check `src/data_utils.py` for utility functions
   - Review `notebooks/01_data_cleaning.py` for data pipeline
   - See `notebooks/03_model_training.py` for model training

## How to Contribute

### Bug Reports
- Open an issue with title "Bug: [description]"
- Include steps to reproduce and expected vs. actual behavior

### Feature Requests
- Open an issue with title "Feature: [description]"
- Explain the use case and why it's valuable

### Code Contributions
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make changes with clear commit messages
4. Test your changes (run data cleaning and model training scripts)
5. Push and open a pull request with a clear description

## Code Style
- Use docstrings for all functions (see `src/data_utils.py` for examples)
- Keep functions focused and single-purpose
- Add comments for complex logic
- Use descriptive variable names

## Testing
Before submitting a PR, verify:
- All Python files compile: `python3 -m py_compile file.py`
- Data cleaning pipeline runs: `cd notebooks && python 01_data_cleaning.py`
- Model training runs: `cd notebooks && python 03_model_training.py`

## Questions?
- Check the README and `data/README.md` for setup help
- Review existing issues before opening a new one
- Feel free to reach out!

---

Thank you for contributing! 🎉
