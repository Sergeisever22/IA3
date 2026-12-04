
import pygame
import numpy as np

from settings import WIDTH, HEIGHT, BIRD_COLOR, MAX_SPEED


PERCEPTION_RADIUS = 25

COHESION_WEIGHT = 0.005
ALIGNMENT_WEIGHT = 0.02
SEPARATION_WEIGHT = 0.2


class Bird:
    def __init__(self):
        self.position = np.array([
            np.random.uniform(0, WIDTH),
            np.random.uniform(0, HEIGHT)
        ], dtype=float)

        self.velocity = np.random.uniform(-1, 1, 2)
        self.velocity = self.normalize(self.velocity) * MAX_SPEED

    def normalize(self, vector):
        length = np.linalg.norm(vector)

        if length == 0:
            return np.zeros(2)

        return vector / length

    def limit_speed(self, vector):
        speed = np.linalg.norm(vector)

        if speed > MAX_SPEED:
            return self.normalize(vector) * MAX_SPEED

        return vector

    def get_neighbors(self, birds):
        neighbors = []

        for other in birds:
            if other is self:
                continue

            distance = np.linalg.norm(other.position - self.position)

            if distance < PERCEPTION_RADIUS:
                neighbors.append(other)

        return neighbors

    def cohesion(self, neighbors):
        if not neighbors:
            return np.zeros(2)

        center = np.mean(
            [bird.position for bird in neighbors],
            axis=0
        )

        desired = center - self.position

        return self.normalize(desired) * COHESION_WEIGHT

    def alignment(self, neighbors):
        if not neighbors:
            return np.zeros(2)

        average_velocity = np.mean(
            [bird.velocity for bird in neighbors],
            axis=0
        )

        desired = self.normalize(average_velocity) * MAX_SPEED

        steering = desired - self.velocity

        return self.normalize(steering) * ALIGNMENT_WEIGHT

    def separation(self, neighbors):
        if not neighbors:
            return np.zeros(2)

        avoidance = np.zeros(2)

        for other in neighbors:
            difference = self.position - other.position
            distance = np.linalg.norm(difference)

            if distance > 0:
                avoidance += difference / distance

        return self.normalize(avoidance) * SEPARATION_WEIGHT

    def update(self, birds):
        neighbors = self.get_neighbors(birds)

        cohesion_force = self.cohesion(neighbors)
        alignment_force = self.alignment(neighbors)
        separation_force = self.separation(neighbors)

        acceleration = (
            cohesion_force +
            alignment_force +
            separation_force
        )

        self.velocity += acceleration
        self.velocity = self.limit_speed(self.velocity)

        self.position += self.velocity

        self.position[0] %= WIDTH
        self.position[1] %= HEIGHT

    def draw(self, screen):
        direction = self.normalize(self.velocity)

        angle = np.arctan2(direction[1], direction[0])

        points = [
            (12, 0),
            (-8, -6),
            (-5, 0),
            (-8, 6)
        ]

        rotated_points = []

        for x, y in points:
            rx = x * np.cos(angle) - y * np.sin(angle)
            ry = x * np.sin(angle) + y * np.cos(angle)

            rotated_points.append((
                self.position[0] + rx,
                self.position[1] + ry
            ))

        pygame.draw.polygon(screen, BIRD_COLOR, rotated_points)
