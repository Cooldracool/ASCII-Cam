import cv2

ASCII_CHARS = "@%#*+=-:."
def frame_to_ascii(frame, width=60):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)

    h, w = gray.shape
    aspect_ratio = h / w
    new_height = int(aspect_ratio * width * 0.55)

    resized = cv2.resize(gray, (width, new_height))

    ascii_str = ""

    for row in resized:
        for pixel in row:
            ascii_str += ASCII_CHARS[int(pixel) * len(ASCII_CHARS) // 256]
        ascii_str += "\n"

    return ascii_str

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    if not ret:
        break

    ascii_frame = frame_to_ascii(frame)

    print("\033[H\033[J", end="")  # clear terminal
    print(ascii_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()