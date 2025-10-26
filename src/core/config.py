"""
Configuration Module
Centralized configuration management for the gesture control system.
"""

from dataclasses import dataclass
from typing import Tuple


@dataclass
class CameraConfig:
    """Camera settings."""
    camera_index: int = 0
    flip_frame: bool = True
    frame_width: int = 640
    frame_height: int = 480


@dataclass
class HandTrackingConfig:
    """Hand tracking parameters."""
    min_detection_confidence: float = 0.7
    min_tracking_confidence: float = 0.5
    max_num_hands: int = 2


@dataclass
class GestureConfig:
    """Gesture detection parameters."""
    click_threshold: int = 25
    pinch_min_distance: int = 20
    pinch_max_distance: int = 200


@dataclass
class ControllerConfig:
    """System controller settings."""
    cursor_smoothing: float = 0.7
    scroll_speed: int = 1
    enable_volume: bool = True
    enable_brightness: bool = True


@dataclass
class UIConfig:
    """UI rendering settings."""
    show_fps: bool = True
    show_landmarks: bool = True
    window_name: str = "AI Gesture Control System"


@dataclass
class AppConfig:
    """Main application configuration."""
    camera: CameraConfig
    hand_tracking: HandTrackingConfig
    gesture: GestureConfig
    controller: ControllerConfig
    ui: UIConfig
    
    @classmethod
    def default(cls) -> 'AppConfig':
        """Create default configuration."""
        return cls(
            camera=CameraConfig(),
            hand_tracking=HandTrackingConfig(),
            gesture=GestureConfig(),
            controller=ControllerConfig(),
            ui=UIConfig()
        )
    
    @classmethod
    def from_dict(cls, config_dict: dict) -> 'AppConfig':
        """
        Create configuration from dictionary.
        
        Args:
            config_dict: Configuration dictionary
            
        Returns:
            AppConfig instance
        """
        return cls(
            camera=CameraConfig(**config_dict.get('camera', {})),
            hand_tracking=HandTrackingConfig(**config_dict.get('hand_tracking', {})),
            gesture=GestureConfig(**config_dict.get('gesture', {})),
            controller=ControllerConfig(**config_dict.get('controller', {})),
            ui=UIConfig(**config_dict.get('ui', {}))
        )
