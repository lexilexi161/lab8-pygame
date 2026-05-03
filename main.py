"""Skeleton Pygame application (Socratic-mode friendly)

This file contains stub functions and TODOs only. Follow the TODOs to
implement a simple app that displays 10 squares moving randomly on the screen.

Do not implement the full logic unless instructed — use the stubs below to
guide step-by-step implementation and learning.
"""

import pygame
import random
from typing import List, Tuple


SQUARE_MIN_SIZE: int = 10
SQUARE_MAX_SIZE: int = 50
MAX_SPEED: float = 300.0
SCREEN_SIZE: Tuple[int, int] = (800, 600)
SQUARE_COUNT: int = 100
SQUARE_SIZE: int = 30


def init_pygame() -> pygame.Surface:
    """Initialize pygame and create the display surface.

    TODO:
    - Call pygame.init()
    - Create and return a pygame display surface with SCREEN_SIZE
    - Set a window caption
    """
    pygame.init()
    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption("Moving Squares")
    return screen


def create_squares(count: int) -> List[dict]:
    """Create initial square data structures.

    Each square should be a dict with at least: x, y, vx, vy, color.

    TODO:
    - Generate `count` squares with random positions inside the screen bounds
    - Give each square a small random velocity (vx, vy)
    - Choose a color for each square (e.g., a tuple (r,g,b))
    - Return the list of square dicts
    """
    squares = []
    for i in range(count):
        size =(random.randint(SQUARE_MIN_SIZE, SQUARE_MAX_SIZE))
        square = {
            "x": random.randint(0, 800),
            "y": random.randint(0, 600),
            "vx": random.uniform(-3, 3),
            "vy": random.uniform(-3, 3),
            "color": (255, 0, 0),
            "size": size,
            "speed": (MAX_SPEED/size)
        
        }
        squares.append(square)
    return squares


def update_squares(squares: List[dict], dt: float) -> None:
    """Update square positions.

    TODO:
    - For each square, update x and y using vx, vy and dt
    - If a square hits a screen edge, reflect its velocity (simple bounce)
    - Keep updates in-place (modify the dicts in `squares`)
    """
    for square in squares:
        square["x"] = square["x"] + square["vx"] * dt
        square["y"] = square["y"] + square["vy"] * dt
        if square["x"] > 800:
            square["vx"] = -square["vx"]
        if square["x"] < 0:
            square["vx"] = -square["vx"]
        if square["y"] > 600:
            square["vy"] = -square["vy"]
        if square["y"] < 0:
            square["vy"] = -square["vy"]


def draw_squares(surface: pygame.Surface, squares: List[dict]) -> None:
    """Draw the squares onto the given surface.

    TODO:
    - Clear the surface (fill with background color)
    - For each square, draw a pygame.Rect at (x, y) with SQUARE_SIZE
    - Flip/update the display in the main loop (do not do it here)
    """
    surface.fill((0, 0, 0))
    for square in squares:
        pygame.draw.rect(surface, square["color"], (square["x"], square["y"], SQUARE_SIZE, SQUARE_SIZE))
    pygame.display.flip()


def handle_events() -> bool:
    """Handle events and return False if the app should quit.

    TODO:
    - Poll pygame events
    - If QUIT or ESC pressed, return False
    - Otherwise return True
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True


def main() -> None:
    """Main function wiring the pieces together."""
    surface = init_pygame()
    squares = create_squares(SQUARE_COUNT)
    clock = pygame.time.Clock()
    while handle_events():
        dt = clock.tick(60) / 1000
        update_squares(squares, dt)
        draw_squares(surface, squares)
    pygame.quit()


if __name__ == "__main__":
    main()