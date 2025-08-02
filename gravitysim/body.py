import pygame
import math

G = 1.0

class Body:
    def __init__(self, x, y, mass, radius, color, name="Unknown"):
        self.name = name
        self.x = x
        self.y = y
        self.mass = mass
        self.radius = radius
        self.color = color
        self.vx = 0
        self.vy = 0
        self.ax = 0
        self.ay = 0
        self.trail = []

    def updatePos(self, dt):
        self.vx += self.ax * dt
        self.vy += self.ay * dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.trail.append((self.x, self.y))

    def grav_betw_obcjts(self, other):
        dx = other.x - self.x
        dy = other.y - self.y
        distance = math.hypot(dx, dy)
        if distance < self.radius + other.radius:
            return
        force = G * self.mass * other.mass / distance**2
        angle = math.atan2(dy, dx)
        self.ax += math.cos(angle) * force / self.mass
        self.ay += math.sin(angle) * force / self.mass

    def draw(self, screen, zoom, to_screen_coords):
        center = to_screen_coords(self.x, self.y)
        scaled_radius = max(1, int(self.radius * zoom))
        pygame.draw.circle(screen, self.color, center, scaled_radius)

        if len(self.trail) > 1:
            scaled_trail = [to_screen_coords(x, y) for x, y in self.trail]
            pygame.draw.lines(screen, self.color, False, scaled_trail, 1)
