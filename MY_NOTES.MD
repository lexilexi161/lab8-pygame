MY NOTES - Lab 8/9/10 - Moving Squares
MAX SPEED AS A FUNCTION OF SIZE
The idea here is bigger squares move slower which makes sense physically. Implemented it as MAX_SPEED / size so a square with size 50 moves slower than one with size 10.
Also had to add speed clamping in update_squares using math.hypot to get the actual speed from vx and vy, then scale both down if over the limit. You cant just subtract from vx and vy separately or you mess up the direction.
JITTER
The idea is to randomly wobble each square's direction a tiny bit every frame so movement feels more organic and less robotic.
Used math.atan2 to get the current angle of the velocity vector, added a small random amount between -10 and 10 degrees, then rebuilt vx and vy using cos and sin. Key thing I learned is that rotation preserves speed magnitude so no need to renormalize after, just rebuild from the same speed value.
FLEE BEHAVIOR
Small squares flee from bigger ones that come within a certain radius (150px). Before coding I thought about it like this: I need to calculate distance between every pair of squares, and if a bigger one is close enough push the smaller one away. The push should be stronger the closer they are, and jitter already handles the randomness so they dont just run in a straight line.
For the implementation I loop through all other squares and skip if same size or smaller. I calculate dx and dy then distance using hypot. If within the radius I calculate a strength value based on how close they are and add to vx/vy in the direction away from the threat. Had to make sure dist > 0 before dividing by it to avoid division by zero if two squares spawn in the same position.
LIFESPAN AND REBIRTH
Each square gets a random lifespan between 30 and 180 seconds. Age gets incremented by dt each frame so its frame rate independent. When age >= lifespan the square gets replaced with a new one. I pulled create_square out into its own function so both create_squares and the rebirth logic can reuse it without duplicating code.
GENERAL NOTES
Some of the features are not implemented as well as i would like, but with all the gaps i had this was very hard to re learn without class i of course used a good bit of ai to catchup, mostly to explain or implement some syntax but i dont like using ai to code full features or solve all the problems for me so i did what i could.,also heavily relied on pygame documentation. I am also sorry for one big commit at the end but i just forgot at some point as it was quite late
I of course understand that a lot of those things will affect my grade,  but i had so much gaps in also other classes that it was hard to do everything right - just giving some context