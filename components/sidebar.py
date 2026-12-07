"""PhysCalc - Sidebar Navigation"""

import streamlit as st
from calculators import get_chapter_names, search_calculators


def render_sidebar():
    """Render sidebar navigation and return selected page."""

    with st.sidebar:
        st.markdown("# ⚛️ PhysCalc")
        st.caption("Class 12 Physics Toolkit")
        st.divider()

        page = st.radio(
            "Navigation",
            [
                "Home",
                "All Calculators",
                "Formula Library",
                "Unit Converter",
                "Calculation History",
                "About"
            ],
            key="physcalc_page"
        )

        st.divider()

        st.markdown("### Chapters")

        chapters = get_chapter_names()

        selected_chapter = st.selectbox(
            "Select chapter",
            chapters,
            key="selected_chapter"
        )

        st.divider()

        st.markdown("### Appearance")

        theme = st.selectbox(
            "Theme",
            ["Light", "Dark"],
            key="physcalc_theme"
        )

        st.divider()

        st.caption("PhysCalc v1.0.0")
        st.caption("Learn • Calculate • Explore")

    return {
        "page": page,
        "chapter": selected_chapter,
        "theme": theme
    }


def render_search():
    """Render a calculator search box."""

    query = st.text_input(
        "🔍 Search calculators",
        placeholder="e.g. Coulomb's law, lens power, resistance..."
    )

    if query.strip():
        results = search_calculators(query)

        if not results:
            st.info("No matching calculators found.")

        return results

    return []