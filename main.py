"""
Screen-Aware Phone Assistant
Entry point. Early prototype: the pipeline below is the plan.
"""

def capture_screen():
    """Phase 1: capture the current phone screen."""
    raise NotImplementedError

def understand_screen(image):
    """Phase 1: describe the screen and its UI elements using a vision model."""
    raise NotImplementedError

def listen():
    """Phase 2: convert the user's spoken goal to text."""
    raise NotImplementedError

def speak(text):
    """Phase 2: speak the instruction to the user."""
    print(f"[Assistant]: {text}")

def next_step(goal, screen_description):
    """Phase 3: decide the next instruction for the user."""
    raise NotImplementedError

def main():
    speak("Hello! What would you like to do on your phone?")

if __name__ == "__main__":
    main()
