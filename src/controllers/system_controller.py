"""
System Controller Module
Manages cursor, volume, brightness, and scroll controls.
"""

import pyautogui
import numpy as np
import logging
from typing import Optional, Tuple
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class SystemController(ABC):
    """Abstract base class for system controllers."""
    
    @abstractmethod
    def execute(self, *args, **kwargs):
        """Execute the control action."""
        pass


class CursorController(SystemController):
    """Controls mouse cursor movement and clicks."""
    
    def __init__(self, smoothing: float = 0.7):
        """
        Initialize cursor controller.
        
        Args:
            smoothing: Smoothing factor for cursor movement (0-1)
        """
        self.screen_width, self.screen_height = pyautogui.size()
        self.smoothing = smoothing
        self.prev_x, self.prev_y = 0, 0
        logger.info(f"CursorController initialized. Screen: {self.screen_width}x{self.screen_height}")
    
    def execute(self, x: int, y: int, frame_width: int, frame_height: int):
        """
        Move cursor based on finger position.
        
        Args:
            x: X coordinate from camera
            y: Y coordinate from camera
            frame_width: Width of camera frame
            frame_height: Height of camera frame
        """
        # Normalize coordinates to screen size
        mouse_x = np.interp(x, [30, frame_width - 30], [0, self.screen_width])
        mouse_y = np.interp(y, [30, frame_height - 30], [0, self.screen_height])
        
        # Apply smoothing
        smooth_x = self.prev_x + (mouse_x - self.prev_x) * self.smoothing
        smooth_y = self.prev_y + (mouse_y - self.prev_y) * self.smoothing
        
        pyautogui.moveTo(smooth_x, smooth_y)
        
        self.prev_x, self.prev_y = smooth_x, smooth_y
    
    def click(self):
        """Perform a mouse click."""
        pyautogui.click()
        logger.debug("Mouse click executed")


class VolumeController(SystemController):
    """Controls system volume (Windows only)."""
    
    def __init__(self):
        """Initialize volume controller."""
        self.volume = None
        self.min_vol = 0
        self.max_vol = 0
        self._setup_volume_control()
    
    def _setup_volume_control(self):
        """Set up Windows volume control using pycaw."""
        try:
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
            
            devices = AudioUtilities.GetSpeakers()
            # Fixed: Use property access instead of method call
            interface = devices.EndpointVolume
            self.volume = interface
            
            vol_range = self.volume.GetVolumeRange()
            self.min_vol = vol_range[0]
            self.max_vol = vol_range[1]
            
            logger.info(f"VolumeController initialized. Range: {self.min_vol} to {self.max_vol}")
        except Exception as e:
            logger.error(f"Failed to initialize volume control: {e}")
            self.volume = None
    
    def execute(self, distance: float, min_distance: int = 20, max_distance: int = 200) -> float:
        """
        Set volume based on finger distance.
        
        Args:
            distance: Distance between thumb and index finger
            min_distance: Minimum distance threshold
            max_distance: Maximum distance threshold
            
        Returns:
            Volume percentage (0-100)
        """
        if self.volume is None:
            return 0
        
        try:
            vol_val = np.interp(distance, [min_distance, max_distance], [self.min_vol, self.max_vol])
            self.volume.SetMasterVolumeLevel(vol_val, None)
            
            vol_percent = np.interp(distance, [min_distance, max_distance], [0, 100])
            return vol_percent
        except Exception as e:
            logger.error(f"Failed to set volume: {e}")
            return 0


class BrightnessController(SystemController):
    """Controls screen brightness."""
    
    def __init__(self):
        """Initialize brightness controller."""
        self._sbc_available = True
        try:
            import screen_brightness_control as sbc
            self.sbc = sbc
            logger.info("BrightnessController initialized")
        except ImportError:
            logger.warning("screen_brightness_control not available")
            self._sbc_available = False
    
    def execute(self, distance: float, min_distance: int = 20, max_distance: int = 200) -> float:
        """
        Set brightness based on finger distance.
        
        Args:
            distance: Distance between thumb and index finger
            min_distance: Minimum distance threshold
            max_distance: Maximum distance threshold
            
        Returns:
            Brightness percentage (0-100)
        """
        brightness_val = np.interp(distance, [min_distance, max_distance], [0, 100])
        
        if self._sbc_available:
            try:
                self.sbc.set_brightness(int(brightness_val))
            except Exception as e:
                logger.error(f"Failed to set brightness: {e}")
        
        return brightness_val


class ScrollController(SystemController):
    """Controls page scrolling."""
    
    def __init__(self, scroll_speed: int = 1):
        """
        Initialize scroll controller.
        
        Args:
            scroll_speed: Number of scroll increments per action
        """
        self.scroll_speed = scroll_speed
        self.is_scrolling = False
        logger.info("ScrollController initialized")
    
    def execute(self, direction: str = "down"):
        """
        Perform scrolling action.
        
        Args:
            direction: "up" or "down"
        """
        if not self.is_scrolling:
            pyautogui.press(direction)
            self.is_scrolling = True
            logger.debug(f"Scroll {direction} executed")
    
    def reset(self):
        """Reset scrolling state."""
        self.is_scrolling = False
