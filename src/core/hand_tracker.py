"""
Hand Tracker Module
Handles MediaPipe hand detection and landmark extraction.
"""

import cv2
import mediapipe as mp
import logging
from typing import List, Tuple, Optional

logger = logging.getLogger(__name__)


class HandTracker:
    """Manages hand detection and tracking using MediaPipe."""
    
    def __init__(self, min_detection_confidence: float = 0.7, 
                 min_tracking_confidence: float = 0.5,
                 max_num_hands: int = 2):
        """
        Initialize the hand tracker.
        
        Args:
            min_detection_confidence: Minimum confidence for hand detection
            min_tracking_confidence: Minimum confidence for hand tracking
            max_num_hands: Maximum number of hands to detect
        """
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
            max_num_hands=max_num_hands
        )
        self.mp_draw = mp.solutions.drawing_utils
        logger.info("HandTracker initialized successfully")
    
    def process_frame(self, frame: cv2.Mat) -> Tuple[cv2.Mat, Optional[object]]:
        """
        Process a video frame to detect hands.
        
        Args:
            frame: BGR image from camera
            
        Returns:
            Tuple of (processed_frame, detection_results)
        """
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        return frame, results
    
    def draw_landmarks(self, frame: cv2.Mat, hand_landmarks) -> cv2.Mat:
        """
        Draw hand landmarks on the frame.
        
        Args:
            frame: Image to draw on
            hand_landmarks: MediaPipe hand landmarks
            
        Returns:
            Frame with drawn landmarks
        """
        self.mp_draw.draw_landmarks(
            frame, 
            hand_landmarks, 
            self.mp_hands.HAND_CONNECTIONS
        )
        return frame
    
    def get_landmark_list(self, hand_landmarks, frame_shape: Tuple[int, int, int]) -> List[List[int]]:
        """
        Extract landmark coordinates from hand detection.
        
        Args:
            hand_landmarks: MediaPipe hand landmarks
            frame_shape: Shape of the frame (height, width, channels)
            
        Returns:
            List of [id, x, y] coordinates for each landmark
        """
        h, w, c = frame_shape
        lm_list = []
        
        for id, lm in enumerate(hand_landmarks.landmark):
            cx, cy = int(lm.x * w), int(lm.y * h)
            lm_list.append([id, cx, cy])
        
        return lm_list
    
    def release(self):
        """Release MediaPipe resources."""
        self.hands.close()
        logger.info("HandTracker resources released")
