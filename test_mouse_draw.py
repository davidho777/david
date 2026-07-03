import subprocess
import time
import pyautogui
import keyboard
import sys

def run_test():
    print("=" * 60)
    print("Automated Verification Script for Mouse Drawing")
    print("=" * 60)
    
    # Get expected screen center and horizontal bounds
    screen_width, screen_height = pyautogui.size()
    center_x = screen_width // 2
    center_y = screen_height // 2
    start_x = center_x - 150
    end_x = center_x + 150
    
    print(f"[Test] Screen configuration: {screen_width}x{screen_height}")
    print(f"[Test] Expected Center: ({center_x}, {center_y})")
    print(f"[Test] Expected Line: from x={start_x} to x={end_x} at y={center_y}")

    # Launch the listener in a background subprocess using Thonny Python
    python_exe = r"C:\Users\user\AppData\Local\Programs\Thonny\python.exe"
    print("[Test] Launching mouse_draw_listener.py in background...")
    process = subprocess.Popen(
        [python_exe, "-u", "mouse_draw_listener.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    # Give the background process time to initialize keyboard hooks
    time.sleep(2.0)

    # Save the original mouse position so we can restore it later
    orig_x, orig_y = pyautogui.position()
    print(f"[Test] Original mouse position: ({orig_x}, {orig_y})")

    # Start tracking mouse position
    positions = []
    
    print("[Test] Simulating press of 'e' key via keyboard library...")
    # Send a virtual key press of 'e'
    keyboard.press_and_release('e')
    
    # Sample mouse coordinates for 2.5 seconds to capture the entire movement
    start_time = time.time()
    while time.time() - start_time < 2.5:
        positions.append(pyautogui.position())
        time.sleep(0.02)
        
    print("[Test] Tracking complete. Terminating background listener...")
    process.terminate()
    try:
        # Read output from background listener to see if it logged events
        stdout, stderr = process.communicate(timeout=1.0)
        print("\n--- Subprocess Stdout ---")
        print(stdout.strip())
        print("-------------------------")
        if stderr.strip():
            print("--- Subprocess Stderr ---")
            print(stderr.strip())
            print("-------------------------")
    except Exception as e:
        print(f"[Test] Failed to retrieve subprocess outputs: {e}")

    # Restore original mouse position
    try:
        pyautogui.moveTo(orig_x, orig_y)
    except Exception:
        pass

    # Analyze recorded positions
    print(f"\n[Test] Recorded {len(positions)} mouse positions during simulation.")
    
    # Filter positions close to center_y (tolerance of 20 pixels to account for drag dynamics/system scaling)
    drawn_points = [p for p in positions if abs(p[1] - center_y) <= 20]
    
    if not drawn_points:
        print("[Test] ERROR: No mouse coordinates were recorded near the vertical center line (y={}).".format(center_y))
        sys.exit(1)
        
    x_coords = [p[0] for p in drawn_points]
    min_x = min(x_coords)
    max_x = max_x = max(x_coords)
    
    print(f"[Test] Recorded X span near vertical center line: from {min_x} to {max_x}")
    print(f"[Test] Expected span: near {start_x} to {end_x}")
    
    # Check if we moved to the start area (left) and drag area (right)
    # We allow some tolerance (e.g., 50 pixels) due to potential startup latency and screen scale differences
    left_match = min_x <= (start_x + 50)
    right_match = max_x >= (end_x - 50)
    
    if left_match and right_match:
        print("\n[Test] SUCCESS: Mouse successfully drew a horizontal line from left to right across the center of the screen!")
        sys.exit(0)
    else:
        print("\n[Test] ERROR: Mouse path did not match the expected horizontal line pattern.")
        print(f"[Test] Left bound reached: {left_match} (min_x: {min_x}, target: <= {start_x + 50})")
        print(f"[Test] Right bound reached: {right_match} (max_x: {max_x}, target: >= {end_x - 50})")
        sys.exit(1)

if __name__ == "__main__":
    run_test()
