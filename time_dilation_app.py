import streamlit as st

G = 6.67430e-11         # Gravitational constant
c = 3e8                 # Speed of light in m/s

def calculate_time_dilation(mass, radius):
    rs = (2 * G * mass) / (c**2)  # Schwarzschild radius
    try:
        dilation_factor = (1 - rs / radius)**-0.5
        return dilation_factor
    except:
        return None

st.set_page_config(page_title="Time Dilation Calculator", layout="centered")
st.title("🕒 Time Dilation Calculator")
st.markdown("Inspired by *Interstellar* - See how time slows near a black hole!")

st.subheader("📥 Enter Parameters")

mass = st.number_input("Mass of the Black Hole (in kg)", value=5.972e30, format="%.2e")
radius = st.number_input("Distance from the Center (in meters)", value=1e7, format="%.2e")

if st.button("Calculate Time Dilation"):
    dilation = calculate_time_dilation(mass, radius)
    if dilation and dilation > 1:
        st.success(f"✅ Time on Earth passes {dilation:.2f}x faster than near the black hole.")
        st.markdown(f"🧍‍♂️ 1 hour near the black hole = **{dilation:.2f} hours** on Earth.")
    else:
        st.error("⚠️ Invalid values: Make sure radius is greater than the Schwarzschild radius.")

st.markdown("---")
st.caption("Project by: Sai Avinash | B.Tech CSE 1st Year")
