"""Core functionality."""


def greet(name: str = "World") -> str:
    """Return a friendly greeting.

    Args:
        name: The name to greet. Defaults to ``"World"``.

    Returns:
        A greeting string.

    Raises:
        TypeError: If ``name`` is not a string.
        ValueError: If ``name`` is empty or whitespace only.
    """
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    if not name.strip():
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"
