from snake import Food,Snake,HEIGHT,WIDTH,GRID_SIZE,RIGHT
import pytest

def test_move_head_forward():
    snake = Snake()
    snake.direction = RIGHT
    head = snake.get_head_position()
    snake.move()
    new_head = snake.get_head_position()
    assert new_head == ((head[0] + GRID_SIZE)% WIDTH , head[1])

def test_turn_reverse_direction():
    snake =Snake()
    snake.length =2
    snake.direction = RIGHT
    snake.turn((-1,0,))
    assert snake.direction == RIGHT

def test_food_position():
    food = Food()
    for i in range(10):
        food.randomize_position()
        x, y = food.position
        assert 0 <= x < WIDTH and x % GRID_SIZE == 0
        assert 0 <= y < HEIGHT and y % GRID_SIZE == 0
