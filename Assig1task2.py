#TASK 02

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

W_Width, W_Height = 1000, 1000
ball_size = 10
balls = []

global_speed_multiplier = 1.0
base_speed = 2
is_frozen = False
is_blinking = False
blink_frame_counter = 0
blink_cycle_frames = 60

def convert_coordinate(x, y):
    a = x - (W_Width / 2)
    b = (W_Height / 2) - y
    return a, b

def get_random_color():
    return [random.uniform(0.2, 1.0), random.uniform(0.2, 1.0), random.uniform(0.2, 1.0)]

def draw_points(x, y, s, color):
    glPointSize(s)
    glColor3f(color[0], color[1], color[2])
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()

def keyboardListener(key, x, y):
    global is_frozen, is_blinking
    if key == b' ':
        is_frozen = not is_frozen
        if is_frozen:
            is_blinking = False
    glutPostRedisplay()

def specialKeyListener(key, x, y):
    global global_speed_multiplier
    if not is_frozen:
        if key == GLUT_KEY_UP:
            global_speed_multiplier *= 1.2
            for ball in balls:
                ball["vx"] *= 1.2
                ball["vy"] *= 1.2
        elif key == GLUT_KEY_DOWN:
            global_speed_multiplier *= 0.8
            for ball in balls:
                ball["vx"] *= 0.8
                ball["vy"] *= 0.8
    glutPostRedisplay()

def mouseListener(button, state, x, y):
    global is_blinking, blink_frame_counter
    if not is_frozen:
        if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
            cx, cy = convert_coordinate(x, y)
            speed = base_speed * global_speed_multiplier
            dx = random.choice([-1, 1]) * random.uniform(0.7, 1.0) * speed
            dy = random.choice([-1, 1]) * random.uniform(0.7, 1.0) * speed
            color = get_random_color()
            balls.append({
                "x": cx,
                "y": cy,
                "vx": dx,
                "vy": dy,
                "color": color,
                "original_color": color.copy()
            })
        elif button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
            is_blinking = not is_blinking
            if is_blinking:
                blink_frame_counter = 0
    glutPostRedisplay()

def display():
    global blink_frame_counter
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    for ball in balls:
        if is_blinking:
            cycle_position = blink_frame_counter % blink_cycle_frames
            color = [0, 0, 0] if cycle_position < blink_cycle_frames // 2 else ball["original_color"]
        else:
            color = ball["original_color"]
        draw_points(ball["x"], ball["y"], ball_size, color)
    glutSwapBuffers()

def animate():
    global blink_frame_counter
    if is_blinking:
        blink_frame_counter += 1
    if not is_frozen:
        maxX = W_Width / 2 - ball_size
        minX = -W_Width / 2 + ball_size
        maxY = W_Height / 2 - ball_size
        minY = -W_Height / 2 + ball_size
        for ball in balls:
            ball["x"] += ball["vx"]
            ball["y"] += ball["vy"]
            if ball["x"] >= maxX or ball["x"] <= minX:
                ball["vx"] *= -1
                ball["x"] = max(min(ball["x"], maxX), minX)
            if ball["y"] >= maxY or ball["y"] <= minY:
                ball["vy"] *= -1
                ball["y"] = max(min(ball["y"], maxY), minY)
    glutPostRedisplay()

def init():
    glClearColor(0, 0, 0, 0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-W_Width/2, W_Width/2, -W_Height/2, W_Height/2, -1, 1)
    glMatrixMode(GL_MODELVIEW)

glutInit()
glutInitWindowSize(W_Width, W_Height)
glutInitWindowPosition(0, 0)
glutInitDisplayMode(GLUT_DEPTH | GLUT_DOUBLE | GLUT_RGB)
glutCreateWindow(b"Amazing Box - OpenGL Bouncing Balls")

init()

glutDisplayFunc(display)
glutIdleFunc(animate)
glutMouseFunc(mouseListener)
glutKeyboardFunc(keyboardListener)
glutSpecialFunc(specialKeyListener)

glutMainLoop()
