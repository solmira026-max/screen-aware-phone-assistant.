# screen-aware-phone-assistant.
# Screen-Aware Phone Assistant

An AI assistant that looks at what's on a phone screen and guides the user by voice, step by step, to complete tasks (for example: "How do I send money on UPI?").

**Status:** Early stage (planning and prototyping)

## Problem
Many people, especially first-time smartphone users and older adults, get stuck on apps and don't know which button to tap next. Text tutorials don't match what they see on their own screen.

## Idea
The assistant reads the current screen, understands the user's goal, and gives spoken instructions like "Tap the green button at the bottom" in the user's language.

## Planned Features
- Screen capture and understanding (screenshot to UI elements)
- Voice input (speech-to-text)
- Voice guidance (text-to-speech)
- Step-by-step task guidance based on the current screen
- Multilingual support (English, Hindi, Marathi)

## Planned Tech Stack
- Python
- Speech-to-text and text-to-speech libraries
- Vision-capable LLM API for screen understanding
- Android (ADB or Accessibility Service) for screen capture

## Roadmap
- [ ] Phase 1: Capture a screenshot and describe it with a vision model
- [ ] Phase 2: Add voice input and voice output
- [ ] Phase 3: Guidance logic (goal, current screen, next step)
- [ ] Phase 4: Multilingual support
- [ ] Phase 5: Testing with real users and final report

## Project Structure
```
screen-aware-phone-assistant/
├── main.py
├── screen/        # screen capture and analysis
├── voice/         # speech input and output
├── guidance/      # step-by-step logic
└── docs/          # architecture and reports
```

## Author
Dnyanam Chavan
TY Diploma, AI & ML, Pune, India
College project

## License
MIT
