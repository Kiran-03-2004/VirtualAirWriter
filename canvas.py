import numpy as np
import cv2

class Canvas:
    def __init__(self):
        self.canvas = None
        self.prev_x = 0
        self.prev_y = 0
        self.color = (255, 0, 255)
        self.mode = "draw"   # draw or erase
        self.brush_thickness = 5
        self.eraser_thickness = 50

    def initialize(self, img):
        if self.canvas is None:
            self.canvas = np.zeros_like(img)

    def draw_buttons(self, img):

        # Color Buttons
        cv2.rectangle(img, (0,0), (100,65), (255,0,255), -1)
        cv2.rectangle(img, (100,0), (200,65), (255,0,0), -1)
        cv2.rectangle(img, (200,0), (300,65), (0,255,0), -1)
        cv2.rectangle(img, (300,0), (400,65), (0,0,255), -1)

        # Eraser Button
        cv2.rectangle(img, (400,0), (550,65), (200,200,200), -1)
        cv2.putText(img, "ERASER", (410,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0,0,0), 2)

        return img

    def check_selection(self, x, y):
        if y < 65:
            if 0 < x < 100:
                self.color = (255,0,255)
                self.mode = "draw"
            elif 100 < x < 200:
                self.color = (255,0,0)
                self.mode = "draw"
            elif 200 < x < 300:
                self.color = (0,255,0)
                self.mode = "draw"
            elif 300 < x < 400:
                self.color = (0,0,255)
                self.mode = "draw"
            elif 400 < x < 550:
                self.mode = "erase"

    def draw(self, img, point, selection_mode=False):

        if point is None:
            self.prev_x, self.prev_y = 0, 0
            return img

        x, y = point

        if selection_mode:
            self.check_selection(x, y)
            self.prev_x, self.prev_y = 0, 0
            return img

        if self.prev_x == 0 and self.prev_y == 0:
            self.prev_x, self.prev_y = x, y

        if self.mode == "draw":
            cv2.line(self.canvas,
                     (self.prev_x, self.prev_y),
                     (x, y),
                     self.color,
                     self.brush_thickness)
        else:
            cv2.line(self.canvas,
                     (self.prev_x, self.prev_y),
                     (x, y),
                     (0,0,0),
                     self.eraser_thickness)

        self.prev_x, self.prev_y = x, y

        return self.merge(img)

    def merge(self, img):
        gray = cv2.cvtColor(self.canvas, cv2.COLOR_BGR2GRAY)
        _, inv = cv2.threshold(gray, 20, 255, cv2.THRESH_BINARY_INV)
        inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)
        img = cv2.bitwise_and(img, inv)
        img = cv2.bitwise_or(img, self.canvas)
        return img

    def clear(self):
        self.canvas = None
