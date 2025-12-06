"""
Independent Screenshot Capture Daemon
Captures screenshots continuously regardless of game state
"""

import os
import time
import signal
import sys
from datetime import datetime
from PIL import ImageGrab

class ScreenshotCapture:
    def __init__(self, screenshot_dir='screenshots', interval=30, initial_delay=5):
        """
        Initialize the screenshot capture daemon
        
        Args:
            screenshot_dir: Directory to save screenshots
            interval: Time between automatic screenshots (seconds)
            initial_delay: Delay before first screenshot (seconds)
        """
        self.screenshot_dir = screenshot_dir
        self.interval = interval
        self.initial_delay = initial_delay
        self.running = True
        self.screenshot_count = 0
        self._create_screenshot_directory()
        
        # Setup graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
        
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully"""
        print("\n\n🛑 Shutdown signal received...")
        self.running = False
    
    def _create_screenshot_directory(self):
        """Create screenshots directory if it doesn't exist"""
        if not os.path.exists(self.screenshot_dir):
            os.makedirs(self.screenshot_dir)
            print(f"✅ Created directory: {os.path.abspath(self.screenshot_dir)}")
        else:
            print(f"✅ Using directory: {os.path.abspath(self.screenshot_dir)}")
    
    def take_screenshot(self):
        """Capture and save a screenshot"""
        try:
            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            filepath = os.path.join(self.screenshot_dir, filename)
            
            # Capture the entire screen
            screenshot = ImageGrab.grab()
            
            # Save the screenshot
            screenshot.save(filepath, 'PNG')
            self.screenshot_count += 1
            
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"📸 [{current_time}] Screenshot #{self.screenshot_count} saved: {filename}")
            return True
        except Exception as e:
            print(f"❌ Screenshot failed: {e}")
            return False
    
    def run(self):
        """Main loop for continuous screenshot capture"""
        print("\n" + "=" * 70)
        print("📸 Screenshot Capture Daemon Started")
        print("=" * 70)
        print(f"⏱️  Capture interval: {self.interval} seconds")
        print(f"⏳ Initial delay: {self.initial_delay} seconds")
        print(f"📁 Save location: {os.path.abspath(self.screenshot_dir)}")
        print("\n💡 Controls:")
        print("   Press Ctrl+C to stop capturing")
        print("=" * 70)
        print()
        
        # Initial delay
        if self.initial_delay > 0:
            print(f"⏳ Waiting {self.initial_delay} seconds before first capture...")
            for i in range(self.initial_delay, 0, -1):
                if not self.running:
                    break
                print(f"   Starting in {i}...", end='\r')
                time.sleep(1)
            print()  # New line after countdown
        
        if not self.running:
            return
        
        print("▶️  Automatic capture started!\n")
        last_screenshot_time = time.time()
        
        try:
            while self.running:
                current_time = time.time()
                
                # Check if it's time for automatic screenshot
                if current_time - last_screenshot_time >= self.interval:
                    self.take_screenshot()
                    last_screenshot_time = current_time
                    
                    # Show next capture time
                    next_capture = self.interval
                    print(f"⏰ Next capture in {next_capture} seconds...\n")
                
                # Small sleep to prevent CPU spinning
                time.sleep(0.5)
                
        except KeyboardInterrupt:
            print("\n\n🛑 Interrupted by user (Ctrl+C)")
        finally:
            print("\n" + "=" * 70)
            print("✅ Screenshot capture stopped")
            print(f"📊 Total screenshots captured: {self.screenshot_count}")
            print(f"📁 Screenshots saved in: {os.path.abspath(self.screenshot_dir)}")
            print("=" * 70 + "\n")


if __name__ == '__main__':
    # Configuration
    SCREENSHOT_DIR = 'screenshots'
    INTERVAL_SECONDS = 30  # Take screenshot every 30 seconds
    INITIAL_DELAY = 5      # Wait 5 seconds before first screenshot
    
    print("\n🎮 Super Mario Bros - Independent Screenshot Capture")
    print("=" * 70)
    
    # Create and run the capture daemon
    capture = ScreenshotCapture(
        screenshot_dir=SCREENSHOT_DIR,
        interval=INTERVAL_SECONDS,
        initial_delay=INITIAL_DELAY
    )
    
    capture.run()