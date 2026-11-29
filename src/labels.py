"""Helpers for displaying text labels."""

def normalize_label(label: str) -> str:
    """Collapse whitespace and trim the label for display."""
    return " ".join(label.split())
