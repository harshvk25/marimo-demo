# analysis.py
# Author: 24ds2000078@ds.study.iitm.ac.in
# This Marimo notebook demonstrates interactive variable dependencies.

import marimo

@marimo.cell
def imports():
    import marimo as mo
    import numpy as np
    return np, mo

# Cell 2: Create an interactive slider
# This cell outputs 'slider' which will be used by downstream cells.
@marimo.cell
def slider_widget(imports):
    np, mo = imports
    slider = mo.ui.slider(start=1, stop=100, value=10, label="Select a number")
    slider
    return slider

# Cell 3: Compute a dependent variable based on slider value
# This creates a clear dependency: 'value' depends on 'slider'
@marimo.cell
def compute_value(slider_widget, imports):
    np, mo = imports
    value = slider_widget.value
    squared = value ** 2  # dependent variable
    return value, squared

# Cell 4: Dynamic markdown output
# This demonstrates reactive documentation based on computed values.
@marimo.cell
def markdown_output(compute_value, imports):
    value, squared = compute_value
    np, mo = imports
    mo.md(f"""
    ## 📊 Interactive Analysis  
    You selected **{value}**.  
    Its square is **{squared}**.

    This output updates automatically whenever you adjust the slider.
    """)
