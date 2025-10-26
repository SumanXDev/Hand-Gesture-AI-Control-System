# System Architecture

## Overview

The AI Gesture Control System follows a modular, layered architecture that separates concerns and promotes maintainability.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        User Interface                        │
│                     (Camera Feed + UI)                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      Main Application                        │
│                        (app.py)                             │
│  - Orchestrates components                                  │
│  - Manages application lifecycle                            │
│  - Handles main event loop                                  │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌──────────────┐    ┌──────────────────┐    ┌──────────────┐
│  Hand        │    │    Gesture       │    │      UI      │
│  Tracker     │───▶│    Detector      │    │   Renderer   │
│              │    │                  │    │              │
│ - MediaPipe  │    │ - Finger state   │    │ - Visual     │
│ - Landmarks  │    │ - Gesture recog  │    │   feedback   │
│ - Detection  │    │ - Classification │    │ - Overlays   │
└──────────────┘    └──────────────────┘    └──────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │   Controllers    │
                    ├──────────────────┤
                    │ - Cursor         │
                    │ - Volume         │
                    │ - Brightness     │
                    │ - Scroll         │
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  System APIs     │
                    ├──────────────────┤
                    │ - PyAutoGUI      │
                    │ - PyCaw          │
                    │ - screen_bright  │
                    └──────────────────┘
```

## Component Details

### 1. Hand Tracker (`src/core/hand_tracker.py`)

**Responsibility**: Detect and track hands using MediaPipe

**Key Methods**:
- `process_frame()`: Processes video frame to detect hands
- `get_landmark_list()`: Extracts landmark coordinates
- `draw_landmarks()`: Visualizes hand skeleton

**Dependencies**: MediaPipe, OpenCV

### 2. Gesture Detector (`src/core/gesture_detector.py`)

**Responsibility**: Analyze hand landmarks to recognize gestures

**Key Methods**:
- `fingers_up()`: Determines which fingers are extended
- `detect_gesture()`: Classifies the current gesture
- `calculate_distance()`: Computes finger distances

**Gesture Types**:
- Cursor Mode (index finger only)
- Click Mode (thumb + index pinch)
- Brightness Mode (thumb + index extended)
- Volume Mode (left hand pinch)
- Scroll Mode (index + middle fingers)

### 3. UI Renderer (`src/core/ui_renderer.py`)

**Responsibility**: Render visual feedback on video frames

**Key Methods**:
- `draw_mode_label()`: Display current mode
- `draw_cursor_indicator()`: Show cursor position
- `draw_control_bar()`: Render volume/brightness bars
- `draw_fps()`: Display performance metrics

### 4. System Controllers (`src/controllers/system_controller.py`)

**Responsibility**: Interface with system APIs for control

**Controllers**:

#### CursorController
- Moves mouse cursor with smoothing
- Handles click events
- Screen coordinate normalization

#### VolumeController
- Windows audio control via PyCaw
- Volume range mapping
- Error handling for unavailable devices

#### BrightnessController
- Screen brightness control
- Cross-platform support
- Graceful degradation

#### ScrollController
- Page scrolling automation
- State management
- Debouncing

### 5. Configuration (`src/core/config.py`)

**Responsibility**: Centralized configuration management

**Configuration Sections**:
- Camera settings (index, resolution, flip)
- Hand tracking parameters (confidence thresholds)
- Gesture thresholds (distances, smoothing)
- Controller settings (enable/disable features)
- UI preferences (FPS, landmarks visibility)

### 6. Main Application (`src/app.py`)

**Responsibility**: Application orchestration and lifecycle

**Key Responsibilities**:
- Initialize all components
- Manage main event loop
- Coordinate gesture detection and control
- Handle cleanup and resource release
- Logging and error handling

## Data Flow

```
Camera Frame
    │
    ▼
[Hand Tracker] ─────▶ Hand Landmarks
    │
    ▼
[Gesture Detector] ──▶ Gesture Result
    │                  (name, confidence, hand_label)
    ▼
[Main App Logic] ────▶ Determine Action
    │
    ▼
[System Controller] ─▶ Execute Action
    │                  (move cursor, adjust volume, etc.)
    ▼
[UI Renderer] ───────▶ Visual Feedback
    │
    ▼
Display Frame
```

## Design Patterns

### 1. **Strategy Pattern**
Used in controllers - different strategies for system control (cursor, volume, brightness)

### 2. **Factory Pattern**
Configuration objects created through factory methods (`AppConfig.default()`)

### 3. **Observer Pattern**
UI rendering observes gesture state changes

### 4. **Single Responsibility**
Each module has one clear responsibility

## Performance Considerations

### Optimization Strategies

1. **Frame Processing**
   - Process at camera's native resolution
   - Minimal color space conversions
   - Efficient landmark extraction

2. **Cursor Smoothing**
   - Exponential smoothing algorithm
   - Reduces jitter without lag
   - Configurable smoothing factor

3. **Resource Management**
   - Proper cleanup of MediaPipe resources
   - Camera release on exit
   - Memory-efficient data structures

4. **Logging**
   - Asynchronous logging (future enhancement)
   - Configurable log levels
   - File rotation

## Error Handling

### Graceful Degradation

- If volume control unavailable, continue with other features
- If brightness control fails, log and continue
- Camera errors trigger clean shutdown

### Logging Strategy

```python
logger.info()    # Startup, shutdown, state changes
logger.debug()   # Detailed gesture detection info
logger.warning() # Non-critical issues
logger.error()   # Critical failures
```

## Extension Points

### Adding New Gestures

1. Define gesture in `GestureDetector`
2. Add detection logic in `detect_gesture()`
3. Create controller if needed
4. Add UI rendering
5. Update documentation

### Adding New Controllers

1. Inherit from `SystemController`
2. Implement `execute()` method
3. Add to `GestureControlApp`
4. Update configuration

## Future Enhancements

1. **Plugin Architecture**: Load gestures and controllers dynamically
2. **ML Model**: Train custom gesture recognition model
3. **Multi-hand Gestures**: Combine both hands for complex actions
4. **Gesture Recording**: Record and replay gesture sequences
5. **Cloud Sync**: Sync settings across devices
6. **API Server**: REST API for remote control

## Security Considerations

- No network communication (fully offline)
- No data collection or transmission
- Local camera access only
- Minimal system permissions required
- Open source for transparency

## Testing Strategy

### Unit Tests
- Test individual gesture detection logic
- Validate coordinate transformations
- Test configuration management

### Integration Tests
- Test component interactions
- Verify end-to-end gesture flow
- Performance benchmarks

### Manual Tests
- Real-world gesture testing
- Different lighting conditions
- Various hand sizes and skin tones
- Performance on different hardware
