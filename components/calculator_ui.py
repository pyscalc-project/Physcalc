"""PhysCalc - Reusable Calculator Interface"""

import math
import streamlit as st

from utilities.validation import validate_number
from utilities.history import add_calculation


def format_result(value):
    """Format numerical results for display."""

    if isinstance(value, bool):
        return str(value)

    if isinstance(value, (int, float)):
        if not math.isfinite(value):
            raise ValueError("Calculation returned a non-finite result.")

        return f"{value:.8g}"

    return str(value)


def render_calculator(calculator, chapter="Physics"):
    """Render an individual calculator and execute its calculation."""

    name = calculator["name"]
    description = calculator.get("description", "")
    formula = calculator.get("formula", "")
    fields = calculator.get("fields", [])
    function = calculator["calculate"]
    unit = calculator.get("unit", "")

    st.subheader(name)

    if description:
        st.caption(description)

    if formula:
        st.markdown(
            f"""
            <div class="formula-card">
                <b>Formula</b><br>
                <span style="font-size:1.15rem">{formula}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    slug = "".join(
        character.lower() if character.isalnum() else "_"
        for character in chapter + "_" + name
    )

    values = {}

    with st.form(key=f"form_{slug}"):

        st.markdown("#### Enter values")

        columns = st.columns(2)

        for index, field in enumerate(fields):
            key, label, default = field

            with columns[index % 2]:
                values[key] = st.number_input(
                    label,
                    value=float(default),
                    key=f"input_{slug}_{key}",
                    format="%.8g"
                )

        submitted = st.form_submit_button(
            "Calculate",
            type="primary",
            use_container_width=True
        )

    if submitted:

        try:
            checked_values = {
                key: validate_number(value, key)
                for key, value in values.items()
            }

            result = function(**checked_values)

            if isinstance(result, (int, float)):
                if not math.isfinite(result):
                    raise ValueError(
                        "Result is outside the supported numerical range."
                    )

            st.markdown(
                f"""
                <div class="result-card">
                    <div style="font-size:0.9rem;color:inherit">
                        CALCULATION RESULT
                    </div>
                    <div class="result-value">
                        {format_result(result)}
                    </div>
                    <div style="font-size:0.95rem">
                        {unit}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            add_calculation(
                chapter=chapter,
                calculator=name,
                inputs=checked_values,
                result=result,
                formula=formula,
                unit=unit
            )

            st.success("Calculation completed successfully.")

            with st.expander("View calculation details"):
                st.write("*Chapter:*", chapter)
                st.write("*Calculator:*", name)
                st.write("*Formula:*", formula or "Not specified")
                st.write("*Inputs:*")

                for key, value in checked_values.items():
                    st.write(f"- {key}: {value}")

                st.write("*Result:*", format_result(result), unit)

        except (ValueError, TypeError, ZeroDivisionError, OverflowError) as error:
            st.error(f"Calculation error: {error}")

        except Exception as error:
            st.error(
                "An unexpected error occurred. "
                "Please check the entered values."
            )
            st.exception(error)


def render_chapter_calculators(chapter, calculators):
    """Display all calculators in a chapter."""

    if not calculators:
        st.info("No calculators are currently available in this chapter.")
        return

    st.markdown(f"## {chapter}")

    st.caption(
        f"{len(calculators)} calculators available in this chapter."
    )

    search = st.text_input(
        "Filter this chapter",
        placeholder="Search by calculator name...",
        key=f"filter_{chapter}"
    )

    filtered = [
        calculator for calculator in calculators
        if search.lower() in calculator["name"].lower()
        or search.lower() in calculator.get("description", "").lower()
    ]

    if not filtered:
        st.warning("No matching calculators.")
        return

    for calculator in filtered:
        with st.expander(calculator["name"], expanded=False):
            render_calculator(calculator, chapter)


def render_all_calculators(chapters):
    """Display calculators grouped by chapter."""

    for chapter, module in chapters.items():
        with st.expander(chapter, expanded=False):
            render_chapter_calculators(
                chapter,
                module.get_calculators()
            )