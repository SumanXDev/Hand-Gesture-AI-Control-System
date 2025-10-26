"""
UI Renderer Module
Handles all visual feedback and overlay rendering.
"""

import cv2
import numpy as np
import logging
from typing import Tuple, Optional

logger = logging.getLogger(__name__)


class UIRenderer:
    """Renders visual feedback and UI elements on video frames."""
    
    # Color constants (BGR format)
    COLOR_YELLOW = (0, 255, 255)
    COLOR_GREEN = (0, 255, 0)
    COLOR_BLUE = (255, 0, 0)
    COLOR_RED = (0, 0, 255)
    COLOR_WHITE = (255, 255, 255)
    
    def __init__(self):
        """Initialize UI renderer."""
        self.font = cv2.FONT_HERSHEY_COMPLEX
        self.font_scale = 1.0
        self.font_thickness = 2
        logger.info("UIRenderer initialized")
    
    def draw_mode_label(self, frame: cv2.Mat, text: str, position: Tuple[int, int], 
                       color: Tuple[int, int, int]) -> cv2.Mat:
        """
        Draw mode label on frame.
        
        Args:
            frame: Image to draw on
            text: Label text
            position: (x, y) position
            color: BGR color tuple
            
        Returns:
            Frame with label drawn
        """
        cv2.putText(frame, text, position, self.font, self.font_scale, color, self.font_thickness)
        return frame
    
    def draw_cursor_indicator(self, frame: cv2.Mat, x: int, y: int) -> cv2.Mat:
        """
        Draw cursor position indicator.
        
        Args:
            frame: Image to draw on
            x: X coordinate
            y: Y coordinate
            
        Returns:
            Frame with cursor indicator
        """
        cv2.circle(frame, (x, y), 10, self.COLOR_YELLOW, cv2.FILLED)
        return frame
    
    def draw_pinch_indicator(self, frame: cv2.Mat, p1: Tuple[int, int], 
                            p2: Tuple[int, int], color: Tuple[int, int, int]) -> cv2.Mat:
        """
        Draw line and circles for pinch gesture.
        
        Args:
            frame: Image to draw on
            p1: First point (x, y)
            p2: Second point (x, y)
            color: BGR color tuple
            
        Returns:
            Frame with pinch indicator
        """
        cv2.circle(frame, p1, 10, color, cv2.FILLED)
        cv2.circle(frame, p2, 10, color, cv2.FILLED)
        cv2.line(frame, p1, p2, color, 3)
        return frame
    
    def draw_control_bar(self, frame: cv2.Mat, value: float, x: int, y: int, 
                        height: int = 250, width: int = 35, 
                        color: Tuple[int, int, int] = None) -> cv2.Mat:
        """
        Draw a vertical control bar (for volume/brightness).
        
        Args:
            frame: Image to draw on
            value: Current value (0-100)
            x: X position of bar
            y: Y position of bar top
            height: Bar height in pixels
            width: Bar width in pixels
            color: BGR color for filled portion
            
        Returns:
            Frame with control bar
        """
        if color is None:
            color = self.COLOR_GREEN
        
        # Draw outline
        cv2.rectangle(frame, (x, y), (x + width, y + height), self.COLOR_RED, 3)
        
        # Draw filled portion
        filled_y = int(np.interp(value, [0, 100], [y + height, y]))
        cv2.rectangle(frame, (x, filled_y), (x + width, y + height), color, cv2.FILLED)
        
        return frame
    
    def draw_info_panel(self, frame: cv2.Mat, gesture_name: str, 
                       value: Optional[float] = None, 
                       position: str = "left") -> cv2.Mat:
        """
        Draw information panel with gesture info.
        
        Args:
            frame: Image to draw on
            gesture_name: Name of current gesture
            value: Optional value to display (0-100)
            position: "left" or "right" side of screen
            
        Returns:
            Frame with info panel
        """
        h, w, _ = frame.shape
        
        if position == "left":
            text_x = 100
            bar_x = 50
        else:
            text_x = w - 200
            bar_x = w - 85
        
        # Draw mode label
        mode_colors = {
            "cursor": self.COLOR_YELLOW,
            "brightness": self.COLOR_YELLOW,
            "volume": self.COLOR_GREEN,
            "scroll": self.COLOR_GREEN,
        }
        
        color = mode_colors.get(gesture_name.lower(), self.COLOR_WHITE)
        self.draw_mode_label(frame, f"{gesture_name.title()} Mode", (text_x, 50), color)
        
        # Draw value bar if provided
        if value is not None:
            self.draw_control_bar(frame, value, bar_x, 150, color=color)
            cv2.putText(frame, f"{gesture_name.title()}: {int(value)}%", 
                       (text_x, 150), self.font, 0.8, color, 2)
        
        return frame
    
    def draw_fps(self, frame: cv2.Mat, fps: float) -> cv2.Mat:
        """
        Draw FPS counter.
        
        Args:
            frame: Image to draw on
            fps: Current FPS value
            
        Returns:
            Frame with FPS counter
        """
        cv2.putText(frame, f"FPS: {int(fps)}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.COLOR_GREEN, 2)
        return frame
