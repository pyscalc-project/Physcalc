# PhysCalc

A Class 12 Physics computational calculator application.

## Objective

To develop an interactive software application that helps
students perform Physics calculations, understand formulas,
and convert common physical units.

## Technologies

- Python
- Streamlit
- Mathematical computation
- Modular programming

## Current Features

- Electrostatics calculators
- Current electricity calculators
- Magnetic force calculator
- Wave optics calculator
- Modern physics calculators
- Unit converter
- Formula library
- Calculation history

## Installation

Install dependencies:

    pip install -r requirements.txt

Run the application:

    python -m streamlit run app.py

## Project Structure

- app.py: Main application and navigation
- calculators/: Chapter-specific calculators
- utilities/: Shared calculation utilities

## Limitations

The current version supports selected Class 12 Physics
calculations. Additional chapters and features are planned.

Calculation history currently uses Streamlit session storage.
It is not permanent database storage.
