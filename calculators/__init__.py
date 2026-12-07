
"""
PhysCalc - Physics Calculators Package

Central registry for all Class 12 Physics chapters.
"""

from . import (
    electrostatics,
    current_electricity,
    magnetism,
    electromagnetic_induction,
    alternating_current,
    electromagnetic_waves,
    optics,
    modern_physics,
    semiconductors,
)


# Central chapter registry
CHAPTERS = {
    "Electrostatics": electrostatics,
    "Current Electricity": current_electricity,
    "Magnetism and Matter": magnetism,
    "Electromagnetic Induction": electromagnetic_induction,
    "Alternating Current": alternating_current,
    "Electromagnetic Waves": electromagnetic_waves,
    "Optics": optics,
    "Modern Physics": modern_physics,
    "Semiconductor Electronics": semiconductors,
}


def get_chapters():
    """Return all registered chapter modules."""
    return CHAPTERS


def get_chapter_names():
    """Return chapter names."""
    return list(CHAPTERS.keys())


def get_calculators(chapter):
    """Return calculators belonging to a chapter."""
    module = CHAPTERS.get(chapter)

    if module is None:
        return []

    return module.get_calculators()


def search_calculators(query):
    """Search all calculators by name or description."""

    query = str(query).strip().lower()

    if not query:
        return []

    results = []

    for chapter, module in CHAPTERS.items():

        for calculator in module.get_calculators():

            searchable = (
                calculator["name"] + " " +
                calculator.get("description", "") + " " +
                calculator.get("formula", "")
            ).lower()

            if query in searchable:
                results.append({
                    "chapter": chapter,
                    **calculator
                })

    return results
