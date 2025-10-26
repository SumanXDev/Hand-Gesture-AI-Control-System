"""
Main Application Module
Orchestrates the gesture control system components.
"""

import cv2
import logging
import time
from typing import Optional

from src.core.hand_tracker import HandTracker
from src.core.gesture_detector import GestureDetector
from src.core.ui_renderer import UIRenderer
from src.core.config import AppConfig
from src.controllers.system_controller import (
    CursorController, VolumeController, 
    BrightnessController, ScrollController
)

logger = logging.getLogger(__name__)


class GestureControlApp:
    """Main application class for gesture control system."""
    
    def __init__(self, config: Optional[AppConfig] = None):
        """
        Initialize the gesture control application.
        
        Args:
            config: Application configuration (uses defaults if None)
        """
        self.config = config or AppConfig.default()
        
        # Initialize components
        self.hand_tracker = HandTracker(
            min_detection_confidence=self.config.hand_tracking.min_detection_confidence,
            min_tracking_confidence=self.config.hand_tracking.min_tracking_confidence,
            max_num_hands=self.config.hand_tracking.max_num_hands
        )
        
        self.gesture_detector = GestureDetector(
            click_threshold=self.config.gesture.click_threshold,
            pinch_min=self.config.gesture.pinch_min_distance,
            pinch_max=self.config.gesture.pinch_max_distance
        )
        
        self.ui_renderer = UIRenderer()
        
        # Initialize controllers
        self.cursor_controller = CursorController(smoothing=self.config.controller.cursor_smoothing)
        self.volume_controller = VolumeController() if self.config.controller.enable_volume else None
        self.brightness_controller = BrightnessController() if self.config.controller.enable_brightness else None
        self.scroll_controller = ScrollController(scroll_speed=self.config.controller.scroll_speed)
        
        # Camera setup
        self.cap = cv2.VideoCapture(self.config.camera.camera_index)
        if self.config.camera.frame_width and self.config.camera.frame_height:
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.config.camera.frame_width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.config.camera.frame_height)
        
        # FPS tracking
        self.prev_time = 0
        self.fps = 0
        
        logger.info("GestureControlApp initialized successfully")
    
    def process_gesture(self, gesture_result, frame):
        """
        Process detected gesture and execute corresponding action.
        
        Args:
            gesture_result: GestureResult object
            frame: Current video frame
            
        Returns:
            Processed frame with UI elements
        """
        h, w, _ = frame.shape
        lm_list = gesture_result.landmarks
        
        if gesture_result.name == GestureDetector.CURSOR_MODE:
            # Cursor control
            x1, y1 = lm_list[8][1], lm_list[8][2]
            self.cursor_controller.execute(x1, y1, w, h)
            
            # Draw cursor indicator
            frame = self.ui_renderer.draw_cursor_indicator(frame, x1, y1)
            frame = self.ui_renderer.draw_info_panel(frame, "Cursor", position="left")
            
            # Check for click gesture (thumb and index close)
            x2, y2 = lm_list[4][1], lm_list[4][2]
            distance = self.gesture_detector.calculate_distance(lm_list[4], lm_list[8])
            if distance < self.config.gesture.click_threshold:
                self.cursor_controller.click()
            
            self.scroll_controller.reset()
        
        elif gesture_result.name == GestureDetector.BRIGHTNESS_MODE and self.brightness_controller:
            # Brightness control
            x1, y1 = lm_list[4][1], lm_list[4][2]
            x2, y2 = lm_list[8][1], lm_list[8][2]
            
            distance = self.gesture_detector.calculate_distance(lm_list[4], lm_list[8])
            brightness_val = self.brightness_controller.execute(
                distance, 
                self.config.gesture.pinch_min_distance,
                self.config.gesture.pinch_max_distance
            )
            
            # Draw UI
            frame = self.ui_renderer.draw_pinch_indicator(frame, (x1, y1), (x2, y2), 
                                                         self.ui_renderer.COLOR_YELLOW)
            frame = self.ui_renderer.draw_info_panel(frame, "Brightness", brightness_val, "left")
            
            self.scroll_controller.reset()
        
        elif gesture_result.name == GestureDetector.VOLUME_MODE and self.volume_controller:
            # Volume control
            x1, y1 = lm_list[4][1], lm_list[4][2]
            x2, y2 = lm_list[8][1], lm_list[8][2]
            
            distance = self.gesture_detector.calculate_distance(lm_list[4], lm_list[8])
            volume_val = self.volume_controller.execute(
                distance,
                self.config.gesture.pinch_min_distance,
                self.config.gesture.pinch_max_distance
            )
            
            # Draw UI
            frame = self.ui_renderer.draw_pinch_indicator(frame, (x1, y1), (x2, y2), 
                                                         self.ui_renderer.COLOR_BLUE)
            frame = self.ui_renderer.draw_info_panel(frame, "Volume", volume_val, "right")
        
        elif gesture_result.name == GestureDetector.SCROLL_MODE:
            # Scroll control
            self.scroll_controller.execute("down")
            frame = self.ui_renderer.draw_info_panel(frame, "Scroll", position="left")
        
        else:
            self.scroll_controller.reset()
        
        return frame
    
    def run(self):
        """Main application loop."""
        logger.info("Starting gesture control application...")
        
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    logger.error("Failed to read from camera")
                    break
                
                # Flip frame if configured
                if self.config.camera.flip_frame:
                    frame = cv2.flip(frame, 1)
                
                # Process hand tracking
                frame, results = self.hand_tracker.process_frame(frame)
                
                # Calculate FPS
                curr_time = time.time()
                self.fps = 1 / (curr_time - self.prev_time) if self.prev_time > 0 else 0
                self.prev_time = curr_time
                
                # Process detected hands
                if results.multi_hand_landmarks:
                    for hand_landmarks, handedness in zip(results.multi_hand_landmarks, 
                                                          results.multi_handedness):
                        # Draw landmarks if enabled
                        if self.config.ui.show_landmarks:
                            frame = self.hand_tracker.draw_landmarks(frame, hand_landmarks)
                        
                        # Get hand label and landmarks
                        hand_label = handedness.classification[0].label.upper()
                        lm_list = self.hand_tracker.get_landmark_list(hand_landmarks, frame.shape)
                        
                        # Detect gesture
                        gesture_result = self.gesture_detector.detect_gesture(
                            hand_landmarks.landmark, hand_label, lm_list
                        )
                        
                        # Process gesture
                        frame = self.process_gesture(gesture_result, frame)
                else:
                    # Reset scroll state when no hands detected
                    self.scroll_controller.reset()
                
                # Draw FPS if enabled
                if self.config.ui.show_fps:
                    frame = self.ui_renderer.draw_fps(frame, self.fps)
                
                # Display frame
                cv2.imshow(self.config.ui.window_name, frame)
                
                # Check for quit
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    logger.info("Quit signal received")
                    break
        
        except KeyboardInterrupt:
            logger.info("Application interrupted by user")
        except Exception as e:
            logger.error(f"Error in main loop: {e}", exc_info=True)
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Release resources and cleanup."""
        logger.info("Cleaning up resources...")
        self.cap.release()
        cv2.destroyAllWindows()
        self.hand_tracker.release()
        logger.info("Cleanup complete")


def setup_logging(level=logging.INFO):
    """
    Configure logging for the application.
    
    Args:
        level: Logging level
    """
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('gesture_control.log')
        ]
    )
