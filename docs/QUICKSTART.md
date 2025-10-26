# Quick Start Guide

## What This System Does

The AI Gesture Control System allows you to control your computer using hand gestures:
- Move your cursor with your finger
- Click by pinching
- Adjust volume and brightness with gestures
- Scroll pages hands-free

## Installation (5 minutes)

### Step 1: Install Python 3.11

1. Download from: https://www.python.org/downloads/release/python-3119/
2. During installation, **check "Add Python to PATH"**
3. Verify: Open PowerShell and run `python --version`

### Step 2: Set Up Project

```powershell
# Navigate to project folder
cd "C:\Users\Asus\Desktop\Gesture Control\gesture-control-system-master"

# Create virtual environment
python -m venv .venv

# Activate it
.\.venv\Scripts\activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 3: Run the Application

```powershell
python main.py
```

## How to Use

### Right Hand Gestures

1. **Move Cursor**: Point with index finger only
2. **Click**: While in cursor mode, bring thumb and index finger together
3. **Brightness**: Extend thumb and index finger, move them apart/together
4. **Scroll**: Extend index and middle fingers

### Left Hand Gestures

1. **Volume**: Pinch thumb and index finger, move apart/together

### Tips for Best Results

- **Lighting**: Use good lighting, avoid backlighting
- **Distance**: Stay 1-2 feet from camera
- **Background**: Plain background works best
- **Camera**: Make sure camera is at eye level

### Quit

Press **Q** to exit

## Troubleshooting

**Camera not working?**
- Check if another app is using the camera
- Try changing `camera_index` in `src/core/config.py`

**Gestures not detected?**
- Ensure your hand is fully visible
- Check lighting conditions
- Keep hand steady for a moment

**Performance issues?**
- Close other applications
- Reduce camera resolution in config
- Check CPU usage

## Need Help?

- Check the full README.md for detailed documentation
- Open an issue on GitHub
- Read ARCHITECTURE.md for technical details

## Next Steps

- Customize settings in `config/settings.yaml`
- Read `docs/CONTRIBUTING.md` to contribute
- Explore the modular code structure in `src/`
