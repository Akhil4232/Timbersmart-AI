# lIve Demo
Try it here: [TimberSmart AI Live](https://akhil-timbersmart.streamlit.app)

# TimberSmart AI - Country Wood Waste Reduction App

A Python + Streamlit app that helps timber workers decide whether to cut a tree, best use, and cut plan to reduce waste.

## Problem
35% wood waste during cutting because people don't know which part is good for furniture vs firewood.

## Solution
- Calculates tree volume using forestry formula: π × r² × h
- Decides Cut / Don't Cut based on diameter, health, species
- Suggests Best Use: Furniture, Doors, Firewood, Poles
- Generates Cut Plan: Planks, Beams, Waste %, Money Saved

## Tech Stack
- Python, Streamlit, Math

## How to Run
1. pip install -r requirements.txt
2. python -m streamlit run app.py

## Future Scope
- Photo upload + AI species detection
- OpenCV for auto diameter measurement
