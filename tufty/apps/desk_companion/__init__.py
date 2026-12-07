# Desk Companion - Milestone 1: hello world + button tester
#
# This is a "superloop", the most common structure in embedded code:
#   while True:
#       react to input -> draw the frame -> show it
#
# screen, badge, color, font, shape and BUTTON_* come from Badgeware,
# so there is nothing to import.

screen.font = font.smart

# A dictionary maps a key to a value. Here: button -> label to show.
BUTTON_NAMES = {
    BUTTON_A: "A (previous)",
    BUTTON_B: "B (play/pause)",
    BUTTON_C: "C (next)",
    BUTTON_UP: "UP (volume +)",
    BUTTON_DOWN: "DOWN (volume -)",
}

# State: variables that live across frames.
last_pressed = "none yet"
press_count = 0

while True:
    # 1. React to input.
    #    pressed() is True for ONE frame, when the button goes down (an "edge").
    for button, name in BUTTON_NAMES.items():
        if badge.pressed(button):
            last_pressed = name
            press_count += 1

    # 2. Draw the frame. (0, 0) is the top-left corner; y grows downwards.
    #    The screen is 320 x 240 pixels.
    screen.pen = color.navy
    screen.shape(shape.rectangle(0, 0, 320, 40))  # title bar
    screen.pen = color.white
    screen.text("Desk Companion", 10, 10)

    screen.text("Last button:", 10, 70)
    screen.pen = color.cyan
    screen.text(last_pressed, 10, 95)

    screen.pen = color.white
    screen.text("Presses: " + str(press_count), 10, 130)

    #    held() is True on EVERY frame while the button is down (a "level").
    if badge.held(BUTTON_B):
        screen.pen = color.orange
        screen.text("B is being held...", 10, 170)

    # 3. Push the frame to the display, read the buttons for the next loop,
    #    and clear the drawing buffer.
    badge.update()
