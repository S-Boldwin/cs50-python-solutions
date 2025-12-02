# Speedy Snake
#### Video Demo: <VIDEO_URL_HERE>


#### Description:This is a project for playing the classical snake game, where a snake moves through the screen and it’s his food. As he eats, he grows larger and the score gets updated. This program can be run by typing python snake.py in the project root. When you run this program, first you encounter a menu, which asks the level—namely 1, 2, 3, or 4—you want to play in. As the level increases, the speed of the snake also increases.

## Classes & Functions

### Snake: Initializes the snake. get_head_position(): Gets the current head position to check later if the snake has eaten the food.turn(): Prevents the snake from moving in the exact reverse direction (e.g., you can’t go from (1,0) to (-1,0)), ensuring it doesn’t bite itself.move(): Moves the snake one grid at a time and calls reset() if the snake bites itself. draw(): Renders the snake on the game surface.handle_keys():Captures arrow - key to influence snake movement


### Food:  Initializes the food object.randomize_position(): Assigns a random, grid-aligned position within screen bounds.draw(): Renders the food on the game surface.

###  Additional Functions: A function (select_level) to prompt the user for the game level (1–4). drawgrid(): Paints the canvas grid where the game is rendered.main(): Initializes pygame, displays the menu, and contains the game loop logic, including score updates, collision detection, and rendering.

## Motivation & Learning: I chose this project because, after going through the CS50 course, the most difficult concept was object-oriented programming, so I used this project to improve in that area. I watched many YouTube videos, read documentation for pygame, and used explanations from ChatGPT to complete it. Working on this project taught me a lot—especially related to object-oriented programming and using the pygame library.

## Future Improvements:This game can be improved by adding a high-score feature that displays the top score even after closing the program. Implementing this will require the game to retain memory of the high score between runs.

## Assets: The font used in the menu is **PlayfairDisplay**, downloaded from Google Fonts.

## Files: snake.py, test_snake.py,README.md, "PlayfairDisplay.ttf", requirements.txt

## Acknowledgements: Thank you, CS50 and Sir David J. Malan, for guiding me. I really appreciate it—it was my first proper learning experience in programming, where I actually completed projects while following the course. Thank you from the bottom of my heart.
