# Contributing to AI Gesture Control System

First off, thank you for considering contributing to the AI Gesture Control System! It's people like you that make this tool better for everyone.

## 🌟 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples** to demonstrate the steps
- **Describe the behavior you observed** and what you expected
- **Include screenshots or GIFs** if possible
- **Provide your environment details**: OS, Python version, package versions

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear and descriptive title**
- **Provide a detailed description** of the suggested enhancement
- **Explain why this enhancement would be useful**
- **List some examples** of how it would be used

### Pull Requests

1. Fork the repository
2. Create a new branch from `main`
3. Make your changes
4. Test your changes thoroughly
5. Update documentation as needed
6. Submit a pull request

## 💻 Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/gesture-control-system.git
cd gesture-control-system

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## 📝 Style Guidelines

### Git Commit Messages

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

### Python Style Guide

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use type hints where appropriate
- Write docstrings for all functions, classes, and modules
- Keep functions small and focused
- Use meaningful variable names

### Code Examples

```python
def calculate_distance(p1: List[int], p2: List[int]) -> float:
    """
    Calculate Euclidean distance between two points.
    
    Args:
        p1: First point [id, x, y]
        p2: Second point [id, x, y]
        
    Returns:
        Distance between points as float
    """
    from math import hypot
    return hypot(p2[1] - p1[1], p2[2] - p1[2])
```

## 🧪 Testing

Before submitting a pull request:

1. Test your changes with different gestures
2. Verify performance (FPS should remain > 20)
3. Check for memory leaks during extended use
4. Test on different camera setups if possible

## 📚 Documentation

- Update the README.md if you change functionality
- Add docstrings to new functions and classes
- Update type hints
- Comment complex logic

## 🏗️ Project Architecture

Understanding the architecture will help you contribute effectively:

```
src/
├── core/              # Core functionality
│   ├── hand_tracker.py      # MediaPipe hand detection
│   ├── gesture_detector.py  # Gesture classification
│   ├── ui_renderer.py       # Visual feedback
│   └── config.py            # Configuration
│
├── controllers/       # System control
│   └── system_controller.py # Cursor, volume, brightness
│
└── app.py            # Main application orchestration
```

## 🎯 Areas for Contribution

We especially welcome contributions in these areas:

- **New Gestures**: Add support for additional hand gestures
- **Performance**: Optimize FPS and reduce latency
- **Cross-platform**: Improve macOS and Linux support
- **UI/UX**: Enhance visual feedback and user interface
- **Documentation**: Improve guides and tutorials
- **Testing**: Add automated tests
- **Accessibility**: Make the system more accessible

## ❓ Questions?

Feel free to open an issue with your question or reach out to the maintainers directly.

## 📜 Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive experience for everyone.

### Our Standards

- Be respectful and considerate
- Welcome newcomers and help them learn
- Accept constructive criticism gracefully
- Focus on what is best for the community

Thank you for contributing! 🙌
