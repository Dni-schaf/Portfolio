from App import count_word_matches
import pytest


# AUFGABE 1
@pytest.mark.parametrize("text, target, expected", [
("The cat sat on the mat", "cat", 1),
("Dog dog DOG dOg", "dog", 4),
("Hello world", "world", 1),
("hello hello HELLO", "hello", 3),
("No matches here", "yes", 0),
("catcat cat catdog", "cat", 1),
("a a a", "a", 3)
])
def test_basis(text, target, expected):
    assert count_word_matches(text, target) == expected


# AUFGABE 2
@pytest.fixture(
    params=[
        ("", "word", 0),
        ("hello world", "", 0),
        ("", "", 0),
        ("hello world", "world", 1),
        (" cat ", "cat", 1),
        ("cat,dog cat", "cat", 1),
        ("x y z", "x", 1)
    ]
)

def edge_case(request):
    return request.param

def test_edge_case(edge_case):
    text, target, expected = edge_case
    assert count_word_matches(text, target) == expected


# AUFGABE 3
@pytest.fixture
def no_text():
    return None, "word", 0

def test_no_text(no_text):
    text, target, expected = no_text
    assert count_word_matches(text, target) == expected


@pytest.fixture
def no_target():
    return "hello world", None, 0

def test_no_target(no_target):
    text, target, expected = no_target
    assert count_word_matches(text, target) == expected


@pytest.fixture(
    params=[
    (123, "word"),
    ("hello world", 456),
    (["hello", "world"], "word"),
    ("hello world", ["world"])
])

def attributionError_case(request):
    return request.param

def test_attributionError_case(attributionError_case):
    text, target = attributionError_case
    with pytest.raises(AttributeError):
        count_word_matches(text, target)
