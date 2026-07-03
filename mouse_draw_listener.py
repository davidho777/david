import time
import pyautogui
import keyboard
import threading
import sys

# Enable pyautogui safety failsafe
pyautogui.FAILSAFE = True

is_drawing = False

def draw_horizontal_line():
    global is_drawing
    if is_drawing:
        return
    is_drawing = True
    try:
        print("\n[Listener] 'e' key press detected! Executing mouse drawing sequence...")
        
        # Get the screen width and height
        screen_width, screen_height = pyautogui.size()
        center_x = screen_width // 2
        center_y = screen_height // 2
        
        print(f"[Listener] Screen dimensions: {screen_width}x{screen_height}")
        
        # 1. Move to the center of the screen
        print(f"[Listener] Moving mouse to center: ({center_x}, {center_y})")
        pyautogui.moveTo(center_x, center_y, duration=0.2)
        
        # 2. Move to the starting point of the horizontal line (e.g., 150 pixels left of center)
        start_x = center_x - 150
        print(f"[Listener] Moving mouse to start position: ({start_x}, {center_y})")
        pyautogui.moveTo(start_x, center_y, duration=0.1)
        
        # 3. Press down and drag to the ending point (e.g., 150 pixels right of center)
        end_x = center_x + 150
        print(f"[Listener] Drawing line from ({start_x}, {center_y}) to ({end_x}, {center_y})...")
        pyautogui.dragTo(end_x, center_y, button='left', duration=0.6)
        
        print("[Listener] Drawing sequence completed successfully.")
    except Exception as e:
        print(f"[Listener] Error during drawing sequence: {e}", file=sys.stderr)
    finally:
        is_drawing = False

def on_key_press(event):
    # Start the drawing task on a separate daemon thread to avoid blocking the keyboard hook thread
    thread = threading.Thread(target=draw_horizontal_line, daemon=True)
    thread.start()

def main():
    print("=" * 60)
    print("Mouse Horizontal Line Drawing Listener")
    print("=" * 60)
    print("Instructions:")
    print("  - Press 'e' on your keyboard to draw a line.")
    print("  - To abort during drawing, quickly move the mouse to any of the 4 corners of the screen.")
    print("  - Press 'Ctrl+C' in this terminal to exit.")
    print("=" * 60)
    
    # Hook the 'e' key press event.
    keyboard.on_press_key('e', on_key_press)
    
    try:
        # Keep the process alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nExiting listener...")

if __name__ == "__main__":
    main()
