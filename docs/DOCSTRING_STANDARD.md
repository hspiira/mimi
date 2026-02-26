# Docstring standard

All new code in this project uses **Google-style** docstrings.

## Module

```python
"""One-line summary.

Optional longer description: purpose, key types, usage.
"""
```

## Class

```python
class SomeClass:
    """One-line summary.

    Optional: responsibility (SRP), key dependencies, extension points.
    """

    def __init__(self, dep: SomeDep) -> None:
        """Initialize the component.

        Args:
            dep: Injected dependency. Description of role.
        """
```

## Function / method

```python
def public_method(self, arg: str, *, flag: bool = False) -> Result:
    """One-line summary.

    Longer description if non-obvious.

    Args:
        arg: Description.
        flag: Optional. Description.

    Returns:
        Description of return value.

    Raises:
        ValueError: When and why.
    """
```

## Rules

- **Public API:** Every exported (non-`_`-prefixed) module, class, and function has a docstring.
- **Private helpers:** At least a one-line docstring for non-trivial `_` functions.
- **Args/Returns/Raises:** Use for non-trivial or public methods; one-liner acceptable for trivial getters.
- **Type hints:** Keep on all public signatures; docstrings complement them.

See **[AGENT_GUIDELINES.md](AGENT_GUIDELINES.md)** for design principles and layer conventions.
