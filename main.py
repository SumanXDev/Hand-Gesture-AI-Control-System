"""
AI Gesture Control System
Main entry point for the application.
"""

import sys
import logging
from src.app import GestureControlApp, setup_logging
from src.core.config import AppConfig


def main():
    """Main entry point."""
    # Setup logging
    setup_logging(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    logger.info("=" * 60)
    logger.info("AI Gesture Control System v2.0")
    logger.info("=" * 60)
    
    try:
        # Load configuration
        config = AppConfig.default()
        
        # Create and run application
        app = GestureControlApp(config)
        
        print("\n" + "=" * 60)
        print("GESTURE CONTROLS:")
        print("=" * 60)
        print("RIGHT HAND:")
        print("  • Index finger only      → Cursor control")
        print("  • Thumb + Index close    → Click")
        print("  • Thumb + Index pinch    → Brightness control")
        print("  • Index + Middle fingers → Scroll down")
        print("\nLEFT HAND:")
        print("  • Thumb + Index pinch    → Volume control")
        print("\nPress 'Q' to quit")
        print("=" * 60 + "\n")
        
        app.run()
        
    except Exception as e:
        logger.error(f"Application error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
