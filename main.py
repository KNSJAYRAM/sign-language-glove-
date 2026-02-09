# Simulated Glove-Based Sign Language Translator

import time

# Each list represents 5 finger bend sensors: [thumb, index, middle, ring, pinky]
# 0 = straight, 100 = fully bent

GESTURES = {
    "HELLO": [0, 0, 0, 0, 0],        # Open hand
    "THANK YOU": [100, 100, 100, 100, 100],  # Fist
    "YES": [0, 0, 100, 100, 100],    # Two fingers up
    "NO": [0, 100, 100, 100, 100],   # Thumb up
}

def get_simulated_sensor_data():
    print("\nEnter 5 finger bend values (0 to 100) separated by spaces:")
    values = input("Values: ").split()
    values = list(map(int, values))
    return values


def recognize_gesture(sensor_values):
    for gesture, pattern in GESTURES.items():
        if sensor_values == pattern:
            return gesture
    return "UNKNOWN GESTURE"

def main():
    print("=== Glove-Based Sign Language Translator (Simulated) ===")
    print("Try these patterns:")
    print("HELLO      -> 0 0 0 0 0")
    print("THANK YOU -> 100 100 100 100 100")
    print("YES        -> 0 0 100 100 100")
    print("NO         -> 0 100 100 100 100")

    while True:
        data = get_simulated_sensor_data()
        gesture = recognize_gesture(data)
        print("\nRecognized Gesture:", gesture)

        time.sleep(1)

if __name__ == "__main__":
    main()
