# Contributing to Face Detection Project

Thank you for your interest in contributing to the Face Detection Project! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

We welcome contributions from the community! Here are the main ways you can contribute:

- 🐛 **Bug Reports**: Report issues and bugs
- 💡 **Feature Requests**: Suggest new features and improvements
- 📝 **Documentation**: Improve or add documentation
- 🔧 **Code Contributions**: Submit pull requests with code changes
- 🧪 **Testing**: Help test the application and report issues

## 📋 Prerequisites

Before contributing, make sure you have:

- Python 3.8 or higher installed
- Git installed and configured
- Basic knowledge of Python and computer vision concepts
- Familiarity with OpenCV and MediaPipe (for code contributions)

## 🛠️ Development Setup

### 1. Fork and Clone the Repository

```bash
# Fork the repository on GitHub
# Then clone your fork
git clone https://github.com/YOUR_USERNAME/face_detection.git
cd face_detection
```

### 2. Set Up Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
# Install development dependencies
pip install -r requirements.txt

# Install additional development tools
pip install pytest black flake8 mypy
```

### 4. Verify Installation

```bash
# Run the application to ensure everything works
python main.py
```

## 🔧 Development Guidelines

### Code Style

We follow PEP 8 style guidelines. Use the following tools to maintain code quality:

```bash
# Format code with Black
black src/ main.py

# Check code style with flake8
flake8 src/ main.py

# Type checking with mypy
mypy src/ main.py
```

### Code Structure

- Keep functions and classes focused on a single responsibility
- Add type hints to all function parameters and return values
- Include comprehensive docstrings for all public functions
- Follow the existing project structure and naming conventions

### Testing

Write tests for new features and bug fixes:

```bash
# Run tests
pytest tests/

# Run tests with coverage
pytest --cov=src tests/
```

## 📝 Contribution Workflow

### 1. Create a Feature Branch

```bash
# Create and switch to a new branch
git checkout -b feature/your-feature-name

# Or for bug fixes
git checkout -b fix/your-bug-description
```

### 2. Make Your Changes

- Write clear, well-documented code
- Add tests for new functionality
- Update documentation as needed
- Follow the existing code style

### 3. Commit Your Changes

```bash
# Stage your changes
git add .

# Commit with a descriptive message
git commit -m "feat: add new face detection model support

- Add support for additional MediaPipe models
- Update configuration options
- Add comprehensive tests
- Update documentation"
```

### 4. Push and Create Pull Request

```bash
# Push your branch to your fork
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear description of changes
- Reference to any related issues
- Screenshots or examples if applicable

## 📋 Pull Request Guidelines

### Before Submitting

- [ ] Code follows the project's style guidelines
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] No new warnings or errors
- [ ] Code is self-documenting with clear variable names

### Pull Request Template

```markdown
## Description
Brief description of the changes made.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] My code follows the style guidelines of this project
- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes

## Additional Notes
Any additional information or context.
```

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Clear Description**: What happened vs. what you expected
2. **Steps to Reproduce**: Detailed steps to reproduce the issue
3. **Environment**: OS, Python version, package versions
4. **Error Messages**: Full error messages and stack traces
5. **Screenshots**: If applicable

### Bug Report Template

```markdown
## Bug Description
[Clear description of the bug]

## Steps to Reproduce
1. [First step]
2. [Second step]
3. [And so on...]

## Expected Behavior
[What you expected to happen]

## Actual Behavior
[What actually happened]

## Environment
- OS: [e.g., Windows 10, macOS 12.0, Ubuntu 20.04]
- Python Version: [e.g., 3.9.7]
- OpenCV Version: [e.g., 4.7.0]
- MediaPipe Version: [e.g., 0.10.0]

## Additional Information
[Any other context about the problem]
```

## 💡 Feature Requests

When suggesting new features:

1. **Clear Description**: What the feature should do
2. **Use Case**: Why this feature would be useful
3. **Implementation Ideas**: How it might be implemented (optional)
4. **Examples**: Similar features in other projects (optional)

## 📚 Documentation

Help improve documentation by:

- Fixing typos and grammatical errors
- Adding missing information
- Improving clarity and readability
- Adding code examples
- Creating tutorials or guides

## 🏷️ Issue Labels

We use the following labels to categorize issues:

- `bug`: Something isn't working
- `enhancement`: New feature or request
- `documentation`: Improvements or additions to documentation
- `good first issue`: Good for newcomers
- `help wanted`: Extra attention is needed
- `question`: Further information is requested

## 🤝 Community Guidelines

- Be respectful and inclusive
- Help others learn and grow
- Provide constructive feedback
- Follow the [Code of Conduct](CODE_OF_CONDUCT.md)

## 📞 Getting Help

If you need help with contributing:

1. Check the [README](README.md) for basic information
2. Look through existing issues and pull requests
3. Ask questions in the issues section
4. Join our community discussions

## 🙏 Recognition

Contributors will be recognized in:
- The project README
- Release notes
- GitHub contributors page

Thank you for contributing to the Face Detection Project! 🎉
