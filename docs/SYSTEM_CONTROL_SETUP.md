# 🎮 System Control Setup Guide

## Problem: Web Apps Can't Control Your System

**Browser security prevents websites from:**
- ❌ Moving your mouse cursor
- ❌ Changing system volume
- ❌ Adjusting screen brightness
- ❌ Performing clicks
- ❌ Scrolling pages

**Solution: WebSocket Bridge Server** ✅

---

## 🚀 Quick Setup (3 Steps)

### Step 1: Install Dependencies

```powershell
# Activate venv
.\.venv\Scripts\activate

# Install WebSocket support
pip install websockets

# Install system control dependencies
pip install pyautogui screen-brightness-control pycaw
```

### Step 2: Start WebSocket Server

Open a **NEW** terminal:

```powershell
# Activate venv
.\.venv\Scripts\activate

# Run the server
python websocket_server.py
```

You'll see:
```
============================================================
System Control WebSocket Server
============================================================
Starting server on ws://0.0.0.0:8765
Screen size: 1920x1080
Volume control: Available
============================================================

Waiting for connections from Streamlit app...
```

**Keep this terminal open!**

### Step 3: Run Streamlit App

Open **ANOTHER** terminal:

```powershell
# Activate venv
.\.venv\Scripts\activate

# Run Streamlit
streamlit run streamlit_app_realtime.py
```

### Step 4: Enable System Control

1. In the Streamlit app sidebar
2. Check ✅ **"Enable System Control"**
3. You should see: 🟢 **"Connected to system control server"**
4. Now your gestures will control your system!

---

## 🎯 How It Works

```
┌─────────────────┐
│  Your Camera    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Streamlit App   │◄─── Detects gestures
│ (Browser)       │
└────────┬────────┘
         │ WebSocket
         ▼
┌─────────────────┐
│ WebSocket Server│◄─── Executes system commands
│ (Python)        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Your Computer   │◄─── Cursor, Volume, Brightness
└─────────────────┘
```

1. **Streamlit app** detects your hand gestures
2. **WebSocket** sends commands to local server
3. **Python server** controls your system
4. **System responds** to your gestures!

---

## 🎨 Features That Work

### ✅ With System Control Enabled

| Gesture | Action | Works? |
|---------|--------|--------|
| ☝️ Index finger | Move cursor | ✅ Yes |
| 👌 Thumb+Index close | Click | ✅ Yes |
| 🤏 Thumb+Index pinch (Right) | Brightness | ✅ Yes |
| 🤏 Thumb+Index pinch (Left) | Volume | ✅ Yes |
| ✌️ Index+Middle | Scroll | ✅ Yes |

### ✅ Always Works (Detection Only)

- Hand detection
- Gesture recognition
- Visual feedback
- FPS counter

---

## 📝 Complete Setup Example

### Terminal 1: WebSocket Server

```powershell
# Navigate to project
cd "C:\Users\Asus\Desktop\Gesture Control\gesture-control-system-master"

# Activate environment
.\.venv\Scripts\activate

# Start server
python websocket_server.py
```

**Output:**
```
[INFO] System Control WebSocket Server
[INFO] Starting server on ws://0.0.0.0:8765
[INFO] Waiting for connections...
```

### Terminal 2: Streamlit App

```powershell
# Same directory
cd "C:\Users\Asus\Desktop\Gesture Control\gesture-control-system-master"

# Activate environment (if not already)
.\.venv\Scripts\activate

# Run app
streamlit run streamlit_app_realtime.py
```

**Browser opens automatically**

### In Browser:

1. Sidebar → Check ✅ "Enable System Control"
2. See: 🟢 "Connected to system control server"
3. Select "Real-Time Webcam 🎥"
4. Click "START"
5. **Move your hand and control your system!**

---

## 🔧 Troubleshooting

### "Server not connected" Warning

**Problem**: Streamlit can't connect to WebSocket server

**Solutions:**

1. **Check server is running:**
   ```powershell
   # You should see server running in other terminal
   ```

2. **Check port 8765 is free:**
   ```powershell
   netstat -ano | findstr :8765
   ```

3. **Firewall blocking:**
   - Allow Python through Windows Firewall
   - Or temporarily disable firewall for testing

4. **Wrong address:**
   - Server runs on `ws://localhost:8765`
   - Check `WEBSOCKET_SERVER` in `streamlit_app_realtime.py`

### Server Crashes

**Problem**: WebSocket server stops

**Solutions:**

1. **Check error message** in server terminal
2. **Missing dependencies:**
   ```powershell
   pip install pyautogui screen-brightness-control pycaw websockets
   ```

3. **Restart server:**
   - Press Ctrl+C to stop
   - Run `python websocket_server.py` again

### Gestures Detected But No Control

**Problem**: Hands detected, but nothing happens

**Solutions:**

1. **Enable system control:**
   - Check ✅ "Enable System Control" in sidebar

2. **Check server connection:**
   - Look for 🟢 "Connected" message
   - If 🟡 yellow, server not running

3. **Check server logs:**
   - Look at server terminal
   - Should see "[INFO] Cursor moved to..." etc.

### Permission Errors

**Problem**: "Access denied" or similar

**Solutions:**

1. **Run as Administrator:**
   - Right-click PowerShell
   - "Run as Administrator"
   - Then run server

2. **Windows Security:**
   - Some features need admin rights
   - Especially brightness control

---

## 🌐 Network Access

### Control from Another Device (Same Network)

**Server Side (Your Computer):**

```powershell
# Run server (already listening on 0.0.0.0)
python websocket_server.py
```

**Client Side (Another Device):**

1. Find your computer's IP:
   ```powershell
   ipconfig
   # Look for IPv4: e.g., 192.168.1.100
   ```

2. Update Streamlit app:
   Edit `streamlit_app_realtime.py`:
   ```python
   WEBSOCKET_SERVER = "ws://192.168.1.100:8765"  # Your IP
   ```

3. Run Streamlit on client device

4. Control your computer remotely! 🎉

---

## 📊 Testing

### Test Server Alone

```python
# test_websocket.py
import asyncio
import websockets
import json

async def test():
    async with websockets.connect("ws://localhost:8765") as ws:
        # Test ping
        await ws.send(json.dumps({"action": "ping"}))
        response = await ws.recv()
        print(f"Response: {response}")
        
        # Test cursor move
        await ws.send(json.dumps({
            "action": "move_cursor",
            "x": 100,
            "y": 100,
            "frame_width": 640,
            "frame_height": 480
        }))
        response = await ws.recv()
        print(f"Response: {response}")

asyncio.run(test())
```

Run:
```powershell
python test_websocket.py
```

---

## 🎯 Advanced Configuration

### Change Server Port

In `websocket_server.py`:
```python
port = 8765  # Change to any free port
```

In `streamlit_app_realtime.py`:
```python
WEBSOCKET_SERVER = "ws://localhost:8765"  # Match the port
```

### Adjust Cursor Smoothing

In `websocket_server.py`:
```python
# In move_cursor method
smooth_x = prev_x + (mouse_x - prev_x) * 0.7  # 0.7 = smoothing factor
```

Higher = more responsive, Lower = smoother

### Change Scroll Speed

In `websocket_server.py`:
```python
# In scroll method
pyautogui.scroll(-3)  # -3 = scroll amount
```

---

## 🔐 Security Notes

### WebSocket Server

- ✅ Runs **locally** only
- ✅ Not exposed to internet
- ✅ Only accepts from localhost by default
- ⚠️ Running on 0.0.0.0 allows network access

### Making It Secure for Network Use

1. **Add authentication:**
   ```python
   # In handle_client
   async def handle_client(websocket, path):
       # First message should be auth token
       auth_msg = await websocket.recv()
       if auth_msg != "YOUR_SECRET_TOKEN":
           await websocket.close()
           return
       # ... rest of code
   ```

2. **Use encryption** (WSS instead of WS)

3. **Firewall rules** to limit access

---

## 📚 Architecture

### Files Involved

```
websocket_server.py     ← System control server
   ↕ (WebSocket)
streamlit_app_realtime.py ← Web interface
   ↕ (WebRTC)
Your Camera            ← Input device
```

### Data Flow

```
Camera Frame
    ↓
[Gesture Detection]
    ↓
[Gesture Recognition]
    ↓
[WebSocket Message] → {"action": "move_cursor", "x": 100, "y": 100}
    ↓
[WebSocket Server]
    ↓
[System API] → pyautogui.moveTo(100, 100)
    ↓
[System Action] → Cursor moves!
```

---

## 🎉 You're Ready!

### Quick Start Checklist

- [ ] Install dependencies: `pip install websockets pyautogui screen-brightness-control pycaw`
- [ ] Terminal 1: `python websocket_server.py`
- [ ] Terminal 2: `streamlit run streamlit_app_realtime.py`
- [ ] Browser: Check ✅ "Enable System Control"
- [ ] See 🟢 "Connected to system control server"
- [ ] Start webcam and control your system!

---

**Your gestures now control your system through the web app!** 🎮✨

Need help? Check server logs in Terminal 1 for debugging info.
