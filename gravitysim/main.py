import pygame
from body import Body
import sys

pygame.init()

WIDTH, HEIGHT = 1000, 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gravity Simulation")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 22)

zoom = 1.0
zoom_step = 0.1

def to_screen_coords(x, y):
    return int(WIDTH / 2 + x * zoom + pan_offset[0]), int(HEIGHT / 2 + y * zoom + pan_offset[1])

def draw_legend(screen, legend_items):
    font = pygame.font.SysFont(None, 24)
    x_offset = 10
    y_offset = 10
    spacing = 30
    for item in legend_items:
        color, name = item
        pygame.draw.circle(screen, color, (x_offset + 10, y_offset + 10), 10)
        text = font.render(name, True, (255, 255, 255))
        screen.blit(text, (x_offset + 25, y_offset))
        y_offset += spacing

def draw_body_info(screen, body):
    lines = [
        f"{body.name}",
        f"Velocity: [x,y]t = [{body.vx: .2f}, {body.vy: .2f}]t",
        f"Acceleration: [x,y]t = [{body.ax: .2f}, {body.ay: .2f}]t",
        f"Location: [x,y]t = [{body.x: .2f}, {body.y: .2f}]t"
    ]
    for i, line in enumerate(lines):
        text = font.render(line, True, (255, 255, 255))
        screen.blit(text, (10, HEIGHT - 100 + i * 20))

sun = Body(x=50, y=20, mass=5000, radius=20, color=(250, 250, 0), name="Sun")
earth = Body(x=225, y=70, mass=950, radius=10, color=(0, 0, 255), name="Earth")
moon = Body(x=240, y=70, mass=25, radius=6, color=(200, 200, 200), name="Moon")
moon.vy = 9
earth.vy = 5

bodies = [earth, moon, sun]
legend_items = [
    ((250, 250, 0), "Sun"),
    ((0, 0, 255), "Earth"),
    ((200, 200, 200), "Moon")
]

running = True
pan_offset = [0, 0]
panning = False
last_mouse_pos = None
selected_body = None

while running:
    dt = clock.tick(2000000) / 250

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEWHEEL:
            if event.y > 0:
                zoom *= (1 + zoom_step)
            elif event.y < 0:
                zoom /= (1 + zoom_step)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                panning = True
                last_mouse_pos = pygame.mouse.get_pos()

                mx, my = event.pos
                for body in bodies:
                    sx, sy = to_screen_coords(body.x, body.y)
                    distance = ((mx - sx) ** 2 + (my - sy) ** 2) ** 0.5
                    if distance <= max(5, body.radius * zoom):
                        selected_body = body
                        break
            elif event.button == 3:
                selected_body = None
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            panning = False
        elif event.type == pygame.MOUSEMOTION and panning:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            dx = mouse_x - last_mouse_pos[0]
            dy = mouse_y - last_mouse_pos[1]
            pan_offset[0] += dx
            pan_offset[1] += dy
            last_mouse_pos = (mouse_x, mouse_y)

    for body in bodies:
        body.ax = body.ay = 0
        for other in bodies:
            if body != other:
                body.grav_betw_obcjts(other)
    for body in bodies:
        body.updatePos(dt)

    screen.fill((0, 0, 0))

    for body in bodies:
        body.draw(screen, zoom, to_screen_coords)

    draw_legend(screen, legend_items)

    if selected_body:
        draw_body_info(screen, selected_body)

    pygame.display.flip()

pygame.quit()
sys.exit()
