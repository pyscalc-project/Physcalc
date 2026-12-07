
"""
PhysCalc - Calculation History Manager

Stores and manages calculation history using Streamlit session state.
History is session-based, not permanent database storage.
"""

import csv
import io
from datetime import datetime, timezone


# ==================================================
# CONFIGURATION
# ==================================================

HISTORY_KEY = "physcalc_calculation_history"
DEFAULT_MAX_HISTORY = 500


# ==================================================
# SESSION STATE ACCESS
# ==================================================

def _get_session_state():
    """Obtain Streamlit session state."""

    try:
        import streamlit as st
        return st.session_state

    except ImportError as exc:
        raise RuntimeError(
            "Streamlit is required to use calculation history."
        ) from exc


# ==================================================
# INITIALIZE HISTORY
# ==================================================

def initialize_history():
    """Initialize the history list if it does not exist."""

    state = _get_session_state()

    if HISTORY_KEY not in state:
        state[HISTORY_KEY] = []

    return state[HISTORY_KEY]


# ==================================================
# ADD CALCULATION
# ==================================================

def add_calculation(
    chapter,
    calculator,
    inputs,
    result,
    formula=None,
    unit=None,
    max_history=DEFAULT_MAX_HISTORY,
    notes=None
):
    """Add a calculation to session history."""

    if max_history < 1:
        raise ValueError("Maximum history must be at least 1.")

    state = _get_session_state()

    if HISTORY_KEY not in state:
        state[HISTORY_KEY] = []

    timestamp = datetime.now(timezone.utc).isoformat()

    record = {
        "id": timestamp,
        "timestamp": timestamp,
        "chapter": str(chapter),
        "calculator": str(calculator),
        "inputs": dict(inputs) if isinstance(inputs, dict) else inputs,
        "result": result,
        "formula": formula,
        "unit": unit,
        "notes": notes,
    }

    history = list(state[HISTORY_KEY])
    history.append(record)

    state[HISTORY_KEY] = history[-max_history:]

    return record


# ==================================================
# RETRIEVE HISTORY
# ==================================================

def get_history(chapter=None, calculator=None, limit=None):
    """Retrieve calculation history with optional filters."""

    history = initialize_history()

    results = list(reversed(history))

    if chapter:
        results = [
            item for item in results
            if item.get("chapter") == chapter
        ]

    if calculator:
        results = [
            item for item in results
            if item.get("calculator") == calculator
        ]

    if limit is not None:
        if limit < 0:
            raise ValueError("Limit cannot be negative.")

        results = results[:limit]

    return results


def get_latest_calculation():
    """Return the latest calculation."""

    history = initialize_history()

    return history[-1] if history else None


def get_history_count():
    """Return the total number of calculations."""

    return len(initialize_history())


# ==================================================
# CLEAR HISTORY
# ==================================================

def clear_history():
    """Delete all calculation records."""

    state = _get_session_state()
    state[HISTORY_KEY] = []

    return True


def delete_calculation(record_id):
    """Delete a calculation using its ID."""

    state = _get_session_state()

    if HISTORY_KEY not in state:
        state[HISTORY_KEY] = []

    original = state[HISTORY_KEY]

    updated = [
        item for item in original
        if item.get("id") != record_id
    ]

    state[HISTORY_KEY] = updated

    return len(updated) != len(original)


# ==================================================
# HISTORY STATISTICS
# ==================================================

def get_history_statistics():
    """Generate statistics about calculation history."""

    history = initialize_history()

    chapter_counts = {}

    for record in history:
        chapter = record.get("chapter", "Unknown")

        chapter_counts[chapter] = (
            chapter_counts.get(chapter, 0) + 1
        )

    return {
        "total_calculations": len(history),
        "chapters_used": len(chapter_counts),
        "chapter_counts": chapter_counts,
    }


# ==================================================
# CSV EXPORT
# ==================================================

def export_history_csv():
    """Export calculation history as CSV text."""

    history = initialize_history()

    output = io.StringIO()

    fieldnames = [
        "id",
        "timestamp",
        "chapter",
        "calculator",
        "inputs",
        "result",
        "formula",
        "unit",
        "notes",
    ]

    writer = csv.DictWriter(
        output,
        fieldnames=fieldnames,
        extrasaction="ignore"
    )

    writer.writeheader()

    for record in history:
        row = record.copy()

        for key in ("inputs", "result"):
            value = row.get(key)

            if isinstance(value, (dict, list, tuple)):
                row[key] = repr(value)

        writer.writerow(row)

    return output.getvalue()


# ==================================================
# HISTORY DISPLAY HELPERS
# ==================================================

def format_history_record(record):
    """Create a readable representation of a history record."""

    timestamp = record.get("timestamp", "")

    try:
        parsed = datetime.fromisoformat(timestamp)

        readable_time = parsed.astimezone().strftime(
            "%d %b %Y, %I:%M:%S %p"
        )

    except (ValueError, TypeError, OverflowError):
        readable_time = str(timestamp)

    result = record.get("result")
    unit = record.get("unit") or ""

    return {
        "time": readable_time,
        "chapter": record.get("chapter", "Unknown"),
        "calculator": record.get("calculator", "Unknown"),
        "inputs": record.get("inputs", {}),
        "result": f"{result} {unit}".strip(),
        "formula": record.get("formula") or "Not specified",
    }
