"""Skeleton Pygame application (Socratic-mode friendly)

This file contains stub functions and TODOs only. Follow the TODOs to
implement a simple app that displays 10 squares moving randomly on the screen.

Do not implement the full logic unless instructed — use the stubs below to
guide step-by-step implementation and learning.
"""
import math
import pygame
import random
from typing import List, Tuple


SCREEN_SIZE: Tuple[int, int] = (800, 600)
SQUARE_COUNT: int = 20
SQUARE_MIN_SIZE: int = 10
SQUARE_MAX_SIZE: int = 50
MAX_SPEED: float = 600.0
FLEE_RADIUS: float = 150.0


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


def create_square() -> dict:
    """Create a single square dict.
    Pulled out of create_squares so rebirth can reuse it.
    """
    size = random.randint(SQUARE_MIN_SIZE, SQUARE_MAX_SIZE)
    square = {
        "x": float(random.randint(0, 800)),
        "y": float(random.randint(0, 600)),
        "vx": random.uniform(-200, 200),
        "vy": random.uniform(-200, 200),
        "color": (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255)),
        "size": size,
        "max_speed": MAX_SPEED / size,
        "lifespan": random.uniform(30, 180),
        "age": 0.0,
        "original_size": size, 
    }
    return square


def create_square_fixed(size: int) -> dict:
    """Create a square with a specific fixed size."""
    square = {
        "x": float(random.randint(0, 800)),
        "y": float(random.randint(0, 600)),
        "vx": random.uniform(-200, 200),
        "vy": random.uniform(-200, 200),
        "color": (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255)),
        "size": size,
        "max_speed": MAX_SPEED / size,
        "lifespan": random.uniform(30, 180),
        "age": 0.0,
        "original_size": size,
    }
    return square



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
        squares.append(create_square())
    return squares


def apply_jitter(square: dict) -> None:
    """Rotate the velocity vector by a small random angle each frame."""
    angle = math.atan2(square["vy"], square["vx"])
    angle += math.radians(random.uniform(-10, 10))
    speed = math.hypot(square["vx"], square["vy"])
    square["vx"] = speed * math.cos(angle)
    square["vy"] = speed * math.sin(angle)


def apply_flee(square: dict, squares: List[dict]) -> None:
    """Push this square away from any bigger squares that are nearby."""
    for other in squares:
        if other is square:
            continue
        if other["size"] <= square["size"]:
            continue
        dx = square["x"] - other["x"]
        dy = square["y"] - other["y"]
        dist = math.hypot(dx, dy)
        if dist < FLEE_RADIUS and dist > 0:
            strength = (FLEE_RADIUS - dist) / FLEE_RADIUS
            square["vx"] += (dx / dist) * strength * 50
            square["vy"] += (dy / dist) * strength * 50


def check_collision(a: dict, b: dict) -> bool:
    #question 3 - using pygame.rect
    rect_a: pygame.rect = pygame.rect(a["x"], a["y"], a["size"], a["size"])
    rect_b: pygame.rect = pygame.rect(b["x"], b["y"], b["size"], b["size"])
    return rect_a.colliderect(rect_b)
    


def apply_eating(squares: List[dict]) -> None:
    """Bigger squares eat smaller squares they collide with."""
    eaten: set = set()  # indices of squares that got eaten this frame

    for i in range(len(squares)):
        for j in range(len(squares)):
            if i == j:
                continue
            if j in eaten:
                continue
            
            if squares[i]["size"] <= squares[j]["size"]:
                continue
            if check_collision(squares[i], squares[j]):
                eaten.add(j)

    # respawn eaten squares at their original size
    for j in eaten:
        original: int = squares[j]["original_size"]
        squares[j] = create_square_fixed(original)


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

        
        #ex 3 removed bouncig logic, remainder = inverse edge
        square["x"] = square["x"] % 800
        square["y"] = square["y"] % 600


        speed = math.hypot(square["vx"], square["vy"])
        if speed > square["max_speed"]:
            scale = square["max_speed"] / speed
            square["vx"] *= scale
            square["vy"] *= scale

        apply_jitter(square)
        apply_flee(square, squares)

        square["age"] += dt

    for i in range(len(squares)):
        if squares[i]["age"] >= squares[i]["lifespan"]:
        #exercise 2 same size rebirth from original_size
            squares[i] = create_square_fixed(squares[i]["original_size"])


def draw_squares(surface: pygame.Surface, squares: List[dict], font: pygame.font.Font, clock: pygame.time.Clock) -> None:
    """Draw the squares onto the given surface.

    TODO:
    - Clear the surface (fill with background color)
    - For each square, draw a pygame.Rect at (x, y) with SQUARE_SIZE
    - Flip/update the display in the main loop (do not do it here)
    """
    surface.fill((0, 0, 0))
    for square in squares:
        pygame.draw.rect(surface, square["color"], (square["x"], square["y"], square["size"], square["size"]))

    # HUD
    fps_text = font.render(f"FPS: {clock.get_fps():.1f}", True, (255, 255, 255))
    surface.blit(fps_text, (10, 10))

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
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return False
    return True


def main() -> None:
    """Main function wiring the pieces together."""
    surface = init_pygame()
    """ implementation of ex 1 5, 10 , 30 squares"""
    squares: List[dict] = []
    squares += [create_square_fixed(25) for _ in range(5)]
    squares += [create_square_fixed(10) for _ in range(10)]
    squares += [create_square_fixed(4)  for _ in range(30)]
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)

    while handle_events():
        dt = clock.tick(60) / 1000
        update_squares(squares, dt)
        draw_squares(surface, squares, font, clock)
    pygame.quit()


if __name__ == "__main__":
    main()