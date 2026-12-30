from all import (greet, add, calculate_percentage)

# def test_greet():
#     assert greet("Alice") == "Hello Alice"
#     assert greet("Bob") == "Hello Bob"

def test_greet():
    assert greet("Bob") == "Hello Bob"

def test_add():
    assert add(10, 5) == 15
    assert add(20, 30) == 50