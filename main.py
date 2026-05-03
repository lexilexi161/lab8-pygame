"""Skeleton Pygame application (Socratic-mode friendly)

This file contains stub functions and TODOs only. Follow the TODOs to
implement a simple app that displays 10 squares moving randomly on the screen.

Do not implement the full logic unless instructed — use the stubs below to
guide step-by-step implementation and learning.
"""

import pygame
import random
from typing import List, Tuple


SCREEN_SIZE: Tuple[int, int] = (800, 600)
SQUARE_COUNT: int = 10
SQUARE_SIZE: int = 30


def init_pygame() -> pygame.Surface:
	"""Initialize pygame and create the display surface.

	TODO:
	- Call pygame.init()
	- Create and return a pygame display surface with SCREEN_SIZE
	- Set a window caption
	"""
	# TODO: implement initialization
	pygame.init()
	screen = pygame.display.set_mode(SCREEN_SIZE)
	pygame.display.set_caption("Some title")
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
	# TODO: implement square creation
	squares = []
	for i in range(SQUARE_COUNT):
        square = {"x": random.randint(0, 800), "y": random.randint(0, 600), "vx": random.uniform(-3, 3), "vy": random.uniform(-3 ,3), "color": (255, 0, 0)}
		squares.append(square)
	return squares
		
		


def update_squares(squares: List[dict], dt: float) -> None:
	"""Update square positions.

	TODO:
	- For each square, update x and y using vx, vy and dt
	- If a square hits a screen edge, reflect its velocity (simple bounce)
	- Keep updates in-place (modify the dicts in `squares`)
	"""
	# TODO: implement update logic
	for square in squares:
        square["x"] = square["x"] + square["vx"] * dt
		square["y"] = square["y"] + square["vy"] * dt
		if ["x"] > 800:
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
	# TODO: implement drawing
	surface.fill(0, 0, 0)
    for square in squares
        pygame.draw.rect(surface, square["color"],(square["x"], square["y"], SQUARE_SIZE, SQUARE_SIZE))
	


def handle_events() -> bool:
	"""Handle events and return False if the app should quit.

	TODO:
	- Poll pygame events
	- If QUIT or ESC pressed, return False
	- Otherwise return True
	"""
	# TODO: implement event handling
	
	for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
	return True

def main() -> None:
	"""Skeleton main function wiring the pieces together.

	TODO:
	- Call init_pygame() to set up the display
	- Create squares via create_squares(SQUARE_COUNT)
	- Run a loop: handle_events(), update_squares(), draw_squares(), cap FPS
	- Cleanly quit pygame on exit
	"""
	# TODO: implement main loop wiring using the helper functions
	raise NotImplementedError("main is a stub — wire initialization, loop, and quit")


if __name__ == "__main__":
	# When you're ready to implement, call main()
	# TODO: remove the NotImplementedError in main and uncomment the next line
	# main()
	pass

