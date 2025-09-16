import time
import keyboard
from pybooklid import LidSensor

def key_down(keycode):  # 49=Space, 125=Down
    if keycode == 49:
        keyboard.press('space')
    elif keycode == 125:
        keyboard.press('down')

def key_up(keycode):
    if keycode == 49:
        keyboard.release('space')
    elif keycode == 125:
        keyboard.release('down')

def key_tap(keycode):
    if keycode == 49:
        keyboard.send('space')
    elif keycode == 125:
        keyboard.send('down')

def main():
    down_is_held = False
    last = None
    last_time = None

    duck_angle = 50
    jump_angle = 35

    with LidSensor() as sensor:
        for angle in sensor.monitor(interval=0.05):
            now = time.time()
            if last is not None and last_time is not None:
                speed = (angle - last) / max(1e-3, (now - last_time))  # deg/sec
                # Quick upward flick → jump
                if speed > 120 and angle > jump_angle:
                    key_tap(49)  # Space
            # Hold down-arrow when nearly closed (duck)
            if angle < duck_angle and not down_is_held:
                key_down(125)
                down_is_held = True
            elif angle >= duck_angle and down_is_held:
                key_up(125)
                down_is_held = False

            last, last_time = angle, now

if __name__ == "__main__":
    main()
