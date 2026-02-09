## Project Overview
This project is a simulated wearable glove-based sign language translation system. 
Instead of using camera-based hand tracking, it uses simulated sensor values that represent finger bend sensors embedded in a glove.

The system:
- Captures sensor values for 5 fingers
- Recognizes predefined gestures
- Maps gestures to meaningful words
- Displays the result in real time

## How It Works
Each finger has a bend value from 0 to 100.
These values act like flex sensors in a glove.
The program compares the input values with predefined gesture patterns and outputs the recognized word.

## Example Gestures
- HELLO: 0 0 0 0 0 (Open hand)
- THANK YOU: 100 100 100 100 100 (Fist)
- YES: 0 0 100 100 100 (Two fingers up)
- NO: 0 100 100 100 100 (Thumb up)

## How to Run
```bash
python main.py
