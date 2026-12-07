import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import math
import csv
import io

from calculators import get_chapter_names, get_calculators
from components.calculator_ui import render_calculator
from components.styling import apply_styling
from utilities.history import (
    initialize_history,
    get_history,
    clear_history,
    get_history_count,
)

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="PhysCalc | Class 12 Physics",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize_history()

# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------

if "physcalc_theme" not in st.session_state:
    st.session_state.physcalc_theme = "Light"

if "physcalc_page" not in st.session_state:
    st.session_state.physcalc_page = "Home"

if "physcalc_chapter" not in st.session_state:
    st.session_state.physcalc_chapter = "Electrostatics"

# ---------------------------------------------------------
# STYLING
# ---------------------------------------------------------

apply_styling(st.session_state.physcalc_theme)

st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.35rem;
        font-weight: 800;
        letter-spacing: -1px;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1rem;
        opacity: 0.75;
        margin-bottom: 1.5rem;
    }
    .section-title {
        font-size: 1.45rem;
        font-weight: 700;
        margin-top: 1.2rem;
        margin-bottom: 0.8rem;
    }
    .physcalc-card {
        padding: 18px;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 14px;
        min-height: 115px;
        margin-bottom: 10px;
    }
    .small-muted {
        opacity: 0.7;
        font-size: 0.9rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# APPLICATION DATA
# ---------------------------------------------------------

CHAPTER_NAMES = get_chapter_names()

if not CHAPTER_NAMES:
    st.error(
        "No chapters were found. Check calculators/_init_.py "
        "and the calculator modules."
    )
    st.stop()


def all_calculators():
    """Return every calculator together with its chapter."""
    result = []

    for chapter in CHAPTER_NAMES:
        try:
            calculators = get_calculators(chapter) or []
            for calculator in calculators:
                result.append((chapter, calculator))
        except Exception as error:
            st.warning(f"Could not load {chapter}: {error}")

    return result


ALL_CALCULATORS = all_calculators()


def calculator_name(calculator):
    return str(
        calculator.get("name")
        or calculator.get("title")
        or calculator.get("label")
        or "Untitled calculator"
    )


def calculator_description(calculator):
    return str(calculator.get("description", ""))


def get_calculator_fields(calculator):
    fields = calculator.get("fields", [])
    return fields if isinstance(fields, (list, tuple)) else []


# ---------------------------------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------------------------------

with st.sidebar:
    st.markdown("# ⚛️ PhysCalc")
    st.caption("Class 12 Physics Calculator Platform")
    st.divider()

    page_options = [
        "Home",
        "All Calculators",
        "Formula Library",
        "Unit Converter",
        "Physics Graphs",
        "Calculation History",
        "About Project",
    ]

    selected_page = st.radio(
        "Navigation",
        page_options,
        index=page_options.index(st.session_state.physcalc_page)
        if st.session_state.physcalc_page in page_options
        else 0,
        key="navigation_radio",
    )

    st.session_state.physcalc_page = selected_page

    st.divider()

    st.markdown("### Chapter selection")

    selected_chapter = st.selectbox(
        "Choose a Class 12 chapter",
        CHAPTER_NAMES,
        index=(
            CHAPTER_NAMES.index(st.session_state.physcalc_chapter)
            if st.session_state.physcalc_chapter in CHAPTER_NAMES
            else 0
        ),
    )

    st.session_state.physcalc_chapter = selected_chapter

    st.divider()

    st.markdown("### Appearance")

    selected_theme = st.selectbox(
        "Theme",
        ["Light", "Dark"],
        index=0 if st.session_state.physcalc_theme == "Light" else 1,
    )

    if selected_theme != st.session_state.physcalc_theme:
        st.session_state.physcalc_theme = selected_theme
        st.rerun()

    st.divider()
    st.caption("Built for Class 12 Physics")
    st.caption("PhysCalc • Version 1.0")


# ---------------------------------------------------------
# COMMON PAGE HEADER
# ---------------------------------------------------------

def page_header(title, subtitle):
    st.markdown(f'<div class="main-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="sub-title">{subtitle}</div>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# HOME PAGE
# ---------------------------------------------------------

def home_page():
    page_header(
        "PhysCalc",
        "A Class 12 Physics calculator and learning platform.",
    )

    st.markdown(
        """
        PhysCalc brings together physics calculators, formula references,
        unit conversions, graphs, and calculation history in one place.
        """
    )

    total_calculators = len(ALL_CALCULATORS)
    total_chapters = len(CHAPTER_NAMES)
    history_count = get_history_count()

    col1, col2, col3 = st.columns(3)

    col1.metric("Physics Chapters", total_chapters)
    col2.metric("Available Calculators", total_calculators)
    col3.metric("Calculations in This Session", history_count)

    st.divider()
    st.subheader("Explore the chapters")

    columns = st.columns(3)

    for index, chapter in enumerate(CHAPTER_NAMES):
        try:
            count = len(get_calculators(chapter) or [])
        except Exception:
            count = 0

        with columns[index % 3]:
            st.markdown(
                f"""
                <div class="physcalc-card">
                    <strong>{chapter}</strong>
                    <p class="small-muted">{count} calculators</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button(
                f"Explore {chapter}",
                key=f"home_chapter_{index}",
                use_container_width=True,
            ):
                st.session_state.physcalc_chapter = chapter
                st.session_state.physcalc_page = "All Calculators"
                st.rerun()

    st.divider()
    st.subheader("What can you do with PhysCalc?")

    features = [
        ("🧮", "Physics calculators", "Calculate important Class 12 Physics quantities."),
        ("📘", "Formula library", "Review formulas and their calculator associations."),
        ("📐", "Unit converter", "Convert commonly used physics quantities."),
        ("📊", "Physics graphs", "Explore selected relationships through graphs."),
        ("🕘", "Calculation history", "Review calculations made during your session."),
    ]

    for icon, title, description in features:
        st.markdown(f"*{icon} {title}*")
        st.caption(description)


# ---------------------------------------------------------
# ALL CALCULATORS PAGE
# ---------------------------------------------------------

def all_calculators_page():
    page_header(
        "Physics Calculators",
        "Choose a chapter, search for a calculator, and enter the required values.",
    )

    chapter = st.selectbox(
        "Select chapter",
        CHAPTER_NAMES,
        index=(
            CHAPTER_NAMES.index(st.session_state.physcalc_chapter)
            if st.session_state.physcalc_chapter in CHAPTER_NAMES
            else 0
        ),
        key="calculator_chapter_select",
    )

    st.session_state.physcalc_chapter = chapter

    search = st.text_input(
        "Search calculators",
        placeholder="Example: force, resistance, wavelength, capacitance...",
    )

    try:
        calculators = get_calculators(chapter) or []
    except Exception as error:
        st.error(f"Unable to load calculators: {error}")
        return

    if search.strip():
        query = search.lower().strip()
        calculators = [
            calculator
            for calculator in calculators
            if query in calculator_name(calculator).lower()
            or query in calculator_description(calculator).lower()
        ]

    st.write(f"*{len(calculators)} calculator(s) found*")

    if not calculators:
        st.info("No matching calculators were found.")
        return

    for index, calculator in enumerate(calculators):
        name = calculator_name(calculator)

        with st.expander(name, expanded=(len(calculators) == 1)):
            description = calculator_description(calculator)

            if description:
                st.caption(description)

            try:
                render_calculator(calculator, chapter=chapter)
            except Exception as error:
                st.error(
                    f"Could not display this calculator. "
                    f"Please check its definition in the chapter file. "
                    f"Technical detail: {error}"
                )


# ---------------------------------------------------------
# FORMULA LIBRARY
# ---------------------------------------------------------

def formula_library_page():
    page_header(
        "Formula Library",
        "Browse formulas associated with the Class 12 Physics calculators.",
    )

    chapter_filter = st.selectbox(
        "Filter by chapter",
        ["All Chapters"] + list(CHAPTER_NAMES),
    )

    search = st.text_input(
        "Search formulas or calculator names",
        placeholder="Search by formula name or description...",
    )

    displayed = 0

    for chapter, calculator in ALL_CALCULATORS:
        if chapter_filter != "All Chapters" and chapter != chapter_filter:
            continue

        name = calculator_name(calculator)
        description = calculator_description(calculator)
        formula = calculator.get("formula", "")

        searchable = f"{name} {description} {formula}".lower()

        if search.strip() and search.lower().strip() not in searchable:
            continue

        with st.expander(f"{chapter} — {name}"):
            if description:
                st.write(description)

            if formula:
                st.markdown("*Formula*")
                st.code(str(formula), language="text")
            else:
                st.info(
                    "No formula description is stored in this calculator definition yet."
                )

            fields = get_calculator_fields(calculator)
            if fields:
                st.markdown("*Required input quantities*")
                for field in fields:
                    if isinstance(field, (list, tuple)) and len(field) >= 2:
                        st.write(f"• {field[1]}")

        displayed += 1

    if displayed == 0:
        st.info("No matching formulas were found.")


# ---------------------------------------------------------
# UNIT CONVERTER
# ---------------------------------------------------------

UNIT_GROUPS = {
    "Length": {
        "metre (m)": 1,
        "kilometre (km)": 1000,
        "centimetre (cm)": 0.01,
        "millimetre (mm)": 0.001,
        "micrometre (µm)": 1e-6,
        "nanometre (nm)": 1e-9,
    },
    "Time": {
        "second (s)": 1,
        "millisecond (ms)": 1e-3,
        "microsecond (µs)": 1e-6,
        "minute (min)": 60,
        "hour (h)": 3600,
    },
    "Mass": {
        "kilogram (kg)": 1,
        "gram (g)": 1e-3,
        "milligram (mg)": 1e-6,
    },
    "Electric Current": {
        "ampere (A)": 1,
        "milliampere (mA)": 1e-3,
        "microampere (µA)": 1e-6,
    },
    "Voltage": {
        "volt (V)": 1,
        "millivolt (mV)": 1e-3,
        "kilovolt (kV)": 1000,
    },
    "Resistance": {
        "ohm (Ω)": 1,
        "kilohm (kΩ)": 1000,
        "megohm (MΩ)": 1e6,
    },
    "Energy": {
        "joule (J)": 1,
        "kilojoule (kJ)": 1000,
        "electronvolt (eV)": 1.602176634e-19,
        "kiloelectronvolt (keV)": 1.602176634e-16,
        "megaelectronvolt (MeV)": 1.602176634e-13,
    },
    "Frequency": {
        "hertz (Hz)": 1,
        "kilohertz (kHz)": 1e3,
        "megahertz (MHz)": 1e6,
        "gigahertz (GHz)": 1e9,
    },
    "Power": {
        "watt (W)": 1,
        "milliwatt (mW)": 1e-3,
        "kilowatt (kW)": 1e3,
    },
    "Charge": {
        "coulomb (C)": 1,
        "millicoulomb (mC)": 1e-3,
        "microcoulomb (µC)": 1e-6,
        "nanocoulomb (nC)": 1e-9,
    },
    "Magnetic Field": {
        "tesla (T)": 1,
        "millitesla (mT)": 1e-3,
        "microtesla (µT)": 1e-6,
    },
    "Capacitance": {
        "farad (F)": 1,
        "millifarad (mF)": 1e-3,
        "microfarad (µF)": 1e-6,
        "nanofarad (nF)": 1e-9,
        "picofarad (pF)": 1e-12,
    },
}


def unit_converter_page():
    page_header(
        "Unit Converter",
        "Convert common physical quantities between compatible units.",
    )

    quantity = st.selectbox("Physical quantity", list(UNIT_GROUPS.keys()))
    units = UNIT_GROUPS[quantity]

    col1, col2 = st.columns(2)

    with col1:
        value = st.number_input(
            "Enter value",
            value=1.0,
            format="%.8g",
        )
        from_unit = st.selectbox("From unit", list(units.keys()))

    with col2:
        to_unit = st.selectbox(
            "To unit",
            list(units.keys()),
            index=min(1, len(units) - 1),
        )

    if st.button("Convert", type="primary", use_container_width=True):
        base_value = value * units[from_unit]
        converted_value = base_value / units[to_unit]

        st.success("Conversion completed")
        st.metric(
            "Converted value",
            f"{converted_value:.10g}",
            delta=f"{to_unit}",
        )

        st.code(
            f"{value:.10g} {from_unit} = {converted_value:.10g} {to_unit}"
        )


# ---------------------------------------------------------
# PHYSICS GRAPHS
# ---------------------------------------------------------

def physics_graphs_page():
    page_header(
        "Physics Graphs",
        "Explore selected mathematical relationships from Class 12 Physics.",
    )

    graph_choice = st.selectbox(
        "Choose a graph",
        [
            "Ohm's Law",
            "Kinetic Energy vs Velocity",
            "Capacitor Charging",
            "Radioactive Decay",
            "Lens Formula Relationship",
        ],
    )

    fig = go.Figure()

    if graph_choice == "Ohm's Law":
        resistance = st.slider("Resistance (Ω)", 1, 100, 10)
        current = np.linspace(0, 5, 100)
        voltage = resistance * current

        fig.add_trace(
            go.Scatter(
                x=current,
                y=voltage,
                mode="lines",
                name="V = IR",
            )
        )
        fig.update_xaxes(title="Current (A)")
        fig.update_yaxes(title="Voltage (V)")
        fig.update_layout(title=f"Ohm's Law — R = {resistance} Ω")

    elif graph_choice == "Kinetic Energy vs Velocity":
        mass = st.number_input("Mass (kg)", min_value=0.01, value=1.0)
        velocity = np.linspace(0, 50, 100)
        energy = 0.5 * mass * velocity**2

        fig.add_trace(
            go.Scatter(
                x=velocity,
                y=energy,
                mode="lines",
                name="KE = ½mv²",
            )
        )
        fig.update_xaxes(title="Velocity (m/s)")
        fig.update_yaxes(title="Kinetic Energy (J)")
        fig.update_layout(title="Kinetic Energy vs Velocity")

    elif graph_choice == "Capacitor Charging":
        resistance = st.number_input(
            "Resistance (Ω)", min_value=1.0, value=1000.0
        )
        capacitance = st.number_input(
            "Capacitance (F)", min_value=1e-9, value=0.001, format="%.8g"
        )
        supply = st.number_input(
            "Supply voltage (V)", min_value=0.1, value=10.0
        )

        tau = resistance * capacitance
        time = np.linspace(0, 5 * tau, 200)
        voltage = supply * (1 - np.exp(-time / tau))

        fig.add_trace(
            go.Scatter(
                x=time,
                y=voltage,
                mode="lines",
                name="Charging voltage",
            )
        )
        fig.update_xaxes(title="Time (s)")
        fig.update_yaxes(title="Capacitor voltage (V)")
        fig.update_layout(title="RC Capacitor Charging")

    elif graph_choice == "Radioactive Decay":
        initial_amount = st.number_input(
            "Initial quantity", min_value=0.1, value=100.0
        )
        half_life = st.number_input(
            "Half-life (time units)", min_value=0.01, value=10.0
        )

        time = np.linspace(0, 5 * half_life, 200)
        amount = initial_amount * np.exp(
            -math.log(2) * time / half_life
        )

        fig.add_trace(
            go.Scatter(
                x=time,
                y=amount,
                mode="lines",
                name="N = N₀e⁻λᵗ",
            )
        )
        fig.update_xaxes(title="Time")
        fig.update_yaxes(title="Remaining quantity")
        fig.update_layout(title="Radioactive Decay")

    elif graph_choice == "Lens Formula Relationship":
        focal_length = st.number_input(
            "Focal length (cm)", min_value=0.1, value=10.0
        )

        object_distance = np.linspace(
            -100, -focal_length - 0.1, 200
        )
        image_distance = (
            object_distance * focal_length
            / (object_distance + focal_length)
        )

        fig.add_trace(
            go.Scatter(
                x=object_distance,
                y=image_distance,
                mode="lines",
                name="v = uf/(u+f)",
            )
        )
        fig.update_xaxes(title="Object distance u (cm)")
        fig.update_yaxes(title="Image distance v (cm)")
        fig.update_layout(title="Thin Lens Formula")

    fig.update_layout(
        template="plotly_white" if st.session_state.physcalc_theme == "Light"
        else "plotly_dark",
        height=480,
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "These are illustrative mathematical plots. "
        "They are not experimental measurements."
    )


# ---------------------------------------------------------
# CALCULATION HISTORY
# ---------------------------------------------------------

def history_page():
    page_header(
        "Calculation History",
        "Review calculations performed during the current application session.",
    )

    records = get_history()

    if not records:
        st.info("No calculations have been recorded in this session yet.")
        return

    if isinstance(records, dict):
        records = list(records.values())

    try:
        dataframe = pd.DataFrame(records)
    except Exception:
        dataframe = pd.DataFrame(
            [{"Calculation": str(record)} for record in records]
        )

    st.metric("Recorded calculations", len(records))
    st.dataframe(dataframe, use_container_width=True, hide_index=True)

    csv_buffer = io.StringIO()
    dataframe.to_csv(csv_buffer, index=False)

    st.download_button(
        "⬇️ Download history as CSV",
        data=csv_buffer.getvalue(),
        file_name="physcalc_history.csv",
        mime="text/csv",
        use_container_width=True,
    )

    st.warning(
        "History is currently stored in the Streamlit session. "
        "It is not a permanent database and may disappear when the session ends."
    )

    if st.button("Clear calculation history", type="secondary"):
        clear_history()
        st.success("History cleared.")
        st.rerun()


# ---------------------------------------------------------
# ABOUT PAGE
# ---------------------------------------------------------

def about_page():
    page_header(
        "About PhysCalc",
        "A digital physics calculation platform for Class 12 students.",
    )

    st.subheader("Project overview")

    st.write(
        """
        PhysCalc is a Python-based educational application developed using
        Streamlit. It provides a collection of calculators for important
        Class 12 Physics topics, along with a formula reference, unit
        conversion tools, selected graphs, and calculation history.
        """
    )

    st.subheader("Objectives")

    objectives = [
        "Make common Physics calculations easier and faster.",
        "Organize calculators according to Class 12 Physics chapters.",
        "Provide a convenient reference for important formulas.",
        "Help students understand selected physical relationships through graphs.",
        "Reduce repetitive manual calculations.",
    ]

    for objective in objectives:
        st.markdown(f"- {objective}")

    st.subheader("Technology used")

    st.markdown(
        """
        - *Python:* Core programming language.
        - *Streamlit:* User interface and web application framework.
        - *NumPy:* Numerical calculations and graph data.
        - *Plotly:* Interactive graphs.
        - *Pandas:* Displaying and exporting calculation history.
        """
    )

    st.subheader("Scope and limitations")

    st.write(
        """
        PhysCalc is an educational calculation tool. Its outputs depend on
        the correctness of the entered values, units, sign conventions,
        and assumptions used by each calculator. It should be used alongside
        textbooks and classroom instruction, not as a replacement for them.
        """
    )

    st.caption("PhysCalc — Version 1.0")


# ---------------------------------------------------------
# MAIN PAGE ROUTER
# ---------------------------------------------------------

page = st.session_state.physcalc_page

if page == "Home":
    home_page()

elif page == "All Calculators":
    all_calculators_page()

elif page == "Formula Library":
    formula_library_page()

elif page == "Unit Converter":
    unit_converter_page()

elif page == "Physics Graphs":
    physics_graphs_page()

elif page == "Calculation History":
    history_page()

elif page == "About Project":
    about_page()

else:
    home_page()

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; opacity:0.65; padding:10px;">
        PhysCalc • Class 12 Physics Calculator Platform<br>
        Built with Python and Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)