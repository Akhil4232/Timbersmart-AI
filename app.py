import streamlit as st
import math

st.set_page_config(page_title="TimberSmart AI", page_icon="🌳", layout="centered")

st.title("🌳 TimberSmart AI")
st.subheader("Country Wood - Cut Smart, Waste Less")
st.write("Enter tree details manually. App will tell you: Cut or Don't Cut, Best Use, and Cut Plan.")

# Input Section
st.header("1. Tree Details")

species = st.selectbox("Select Tree Species", ["Mango", "Neem", "Tamarind", "Jackfruit", "Eucalyptus", "Acacia / Babool", "Other Country Wood"])
diameter = st.number_input("Diameter of Trunk (in feet)", min_value=0.5, max_value=10.0, value=2.0, step=0.1)
height = st.number_input("Height of Tree (in feet)", min_value=5.0, max_value=100.0, value=20.0, step=1.0)
health = st.selectbox("Tree Health", ["Healthy", "Slightly Diseased", "Hollow / Rotten", "Dry / Dead"])
purpose = st.selectbox("What do you want to make?", ["Furniture", "Doors / Windows", "Firewood", "Poles / Scaffolding", "Tools / Handles", "Not Sure - Suggest Best"])

# Logic
def get_best_use(species, health):
    if health == "Hollow / Rotten" or health == "Dry / Dead":
        return "Firewood / Charcoal only", "Do not use for furniture. Wood is weak."
    mapping = {
        "Mango": ("Furniture, Doors, Packing Boxes", "Soft wood, good for indoor furniture. Avoid heavy load beams."),
        "Neem": ("Furniture, Agri Tools, Insect-proof Wood", "Very valuable. Natural insect repellent. Do not waste as firewood."),
        "Tamarind": ("Heavy Furniture, Tool Handles, Carving", "Very hard and strong. Best for handles and carving."),
        "Jackfruit": ("Furniture, Doors, Musical Instruments", "Good color and finish. Keep away from rain, it rots fast."),
        "Eucalyptus": ("Paper, Poles, Firewood, Scaffolding", "Fast growing. Best for poles and firewood, not premium furniture."),
        "Acacia / Babool": ("Firewood, Charcoal, Small Tools", "High heat value. Best for firewood and charcoal."),
        "Other Country Wood": ("Furniture / Firewood - Need Expert Check", "Please check with local timber expert.")
    }
    return mapping.get(species, ("Furniture", "General use"))

def get_cut_decision(diameter, height, health, species):
    if health in ["Hollow / Rotten", "Dry / Dead"]:
        return "CUT - Only for Firewood", "Tree is not healthy. Cut only for firewood/charcoal. Do not waste for furniture."
    if diameter < 1.0:
        return "DON'T CUT YET", "Tree is too young. Wait 2-3 years. Value will increase 2x."
    if diameter < 1.5 and height < 15:
        return "DON'T CUT YET", "Tree is still growing. Let it mature for better yield."
    if species in ["Neem", "Tamarind"] and diameter < 1.8:
        return "WAIT - High Value Tree", "Neem and Tamarind gain huge value after 1.8ft diameter. Wait if possible."
    return "CUT - GOOD TO GO", "Tree is mature and healthy. You can cut with proper plan."

def get_cut_plan(diameter, height, species):
    # Volume in cubic feet
    radius = diameter / 2
    volume = math.pi * (radius ** 2) * height
    # Usable wood % based on species
    usable_percent = 65 if species in ["Mango", "Neem", "Jackfruit"] else 55
    usable_volume = volume * usable_percent / 100
    waste_percent = 100 - usable_percent
    # Estimate planks: 1 plank = 6ft x 1ft x 0.1ft = 0.6 cubic ft
    planks = int(usable_volume / 0.6)
    beams = int(usable_volume / 2.5)
    # Money saved: assume Rs 1200 per cubic ft for country wood furniture
    money_saved = int(volume * 0.23 * 1200)  # 23% waste saved vs normal cutting
    return volume, usable_volume, waste_percent, planks, beams, money_saved

if st.button("🌳 Analyze Tree", type="primary"):
    decision, reason = get_cut_decision(diameter, height, health, species)
    best_use, best_use_reason = get_best_use(species, health)
    volume, usable_volume, waste_percent, planks, beams, money_saved = get_cut_plan(diameter, height, species)

    st.header("2. AI Report")

    # Color box based on decision
    if "DON'T" in decision or "WAIT" in decision:
        st.error(f"**Decision: {decision}**")
    elif "Firewood" in decision:
        st.warning(f"**Decision: {decision}**")
    else:
        st.success(f"**Decision: {decision}**")

    st.write(f"**Reason:** {reason}")

    st.subheader("Best Use")
    st.info(f"**{best_use}** - {best_use_reason}")
    st.write(f"**Your Purpose:** {purpose}")

    st.subheader("Cut Plan - How Much Wood You Will Get")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Volume", f"{volume:.1f} cu.ft")
    col2.metric("Usable Wood", f"{usable_volume:.1f} cu.ft")
    col3.metric("Waste", f"{waste_percent}%")

    st.write(f"**Estimated Output:**")
    st.write(f"- {planks} Planks (6ft x 1ft)")
    st.write(f"- {beams} Beams / Logs")
    st.write(f"- Waste only {waste_percent}% vs normal 35%")

    st.success(f"💰 **Money Saved by Smart Cutting:** Approx ₹{money_saved:,}")

    st.subheader("Safety Check")
    st.write("- Check local forest department permission before cutting")
    st.write("- Protected species need special permit")
    st.write("- Do not cut near houses / power lines without expert help")

st.caption("TimberSmart AI - Built for Country Wood | Reduce Waste, Save Trees")