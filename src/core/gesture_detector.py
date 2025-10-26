"""
Gesture Detector Module
Analyzes hand landmarks to recognize specific gestures.
"""

import logging
from typing import List
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class GestureResult:
    """Result of gesture detection."""
    name: str
    confidence: float
    hand_label: str
    landmarks: List


class GestureDetector:
    """Detects and classifies hand gestures."""
    
    # MediaPipe finger tip landmark IDs
    FINGER_TIP_IDS = [8, 12, 16, 20]
    
    # Gesture type constants
    CURSOR_MODE = "cursor"
    CLICK_MODE = "click"
    BRIGHTNESS_MODE = "brightness"
    VOLUME_MODE = "volume"
    SCROLL_MODE = "scroll"
    IDLE = "idle"
    
    def __init__(self, click_threshold: int = 25, pinch_min: int = 20, pinch_max: int = 200):
        """
        Initialize gesture detector.
        
        Args:
            click_threshold: Distance threshold for click detection
            pinch_min: Minimum pinch distance
            pinch_max: Maximum pinch distance
        """
        self.click_threshold = click_threshold
        self.pinch_min = pinch_min
        self.pinch_max = pinch_max
        logger.info("GestureDetector initialized")
    
    def fingers_up(self, landmarks) -> List[int]:
        """
        Determine which fingers are extended.
        
        Args:
            landmarks: MediaPipe hand landmarks
            
        Returns:
            List of 5 integers (1=up, 0=down) for [thumb, index, middle, ring, pinky]
        """
        fingers = []
        
        # Thumb (check x-coordinate for right hand)
        if landmarks[4].x < landmarks[3].x:
            fingers.append(1)
        else:
            fingers.append(0)
        
        # Other four fingers (check y-coordinate)
        for tip_id in self.FINGER_TIP_IDS:
            if landmarks[tip_id].y < landmarks[tip_id - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)
        
        return fingers
    
    def detect_gesture(self, landmarks, hand_label: str, lm_list: List) -> GestureResult:
        """
        Detect the current gesture being performed.
        
        Args:
            landmarks: MediaPipe hand landmarks
            hand_label: "LEFT" or "RIGHT"
            lm_list: List of landmark coordinates
            
        Returns:
            GestureResult object with detected gesture information
        """
        fingers = self.fingers_up(landmarks)
        finger_count = sum(fingers)
        
        if hand_label == "RIGHT":
            # Only index finger up - cursor control
            if fingers[1] == 1 and finger_count == 1:
                return GestureResult(
                    name=self.CURSOR_MODE,
                    confidence=1.0,
                    hand_label=hand_label,
                    landmarks=lm_list
                )
            
            # Thumb and index up - brightness control
            elif fingers[0] == 1 and fingers[1] == 1 and finger_count == 2:
                return GestureResult(
                    name=self.BRIGHTNESS_MODE,
                    confidence=1.0,
                    hand_label=hand_label,
                    landmarks=lm_list
                )
            
            # Index and middle finger up - scroll
            elif fingers[1] == 1 and fingers[2] == 1 and finger_count == 2:
                return GestureResult(
                    name=self.SCROLL_MODE,
                    confidence=1.0,
                    hand_label=hand_label,
                    landmarks=lm_list
                )
        
        elif hand_label == "LEFT":
            # Left hand always controls volume with pinch gesture
            return GestureResult(
                name=self.VOLUME_MODE,
                confidence=1.0,
                hand_label=hand_label,
                landmarks=lm_list
            )
        
        return GestureResult(
            name=self.IDLE,
            confidence=0.0,
            hand_label=hand_label,
            landmarks=lm_list
        )
    
    @staticmethod
    def calculate_distance(p1: List[int], p2: List[int]) -> float:
        """
        Calculate Euclidean distance between two points.
        
        Args:
            p1: [id, x, y] for first point
            p2: [id, x, y] for second point
            
        Returns:
            Distance between points
        """
        from math import hypot
        return hypot(p2[1] - p1[1], p2[2] - p1[2])
