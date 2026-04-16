import streamlit as st
import base64


#background--------------------------------------------------------------------

def get_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

img_base64 = get_base64("gradient6.webp")

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{img_base64}");
        background-size: cover;
        background-position: center;
    }}
    </style>
    """,
    unsafe_allow_html=True
)
#--------------------------------------------------------------------


#title--------------------------------------------------------------------
st.title("Fantasyland 🏰₊˚⊹♡🎠✨")


st.markdown(
    """
    <div style="background-color:#f0f2f6; padding:10px 14px; border-radius:8px; border:1px solid #ccc;">
        <b>Welcome to Fantasyland!</b><br><br>
        Unleash Your Dreams…
        Discover More Disney Magic in Fantasyland!
    </div>
    """,
    unsafe_allow_html=True
)

#button widget--------------------------------------------------------------------
if st.button("⬅ Back to Home 🏠"):
    st.switch_page("Home.py")
# --------------------------------------------------------------------


#API Call--------------------------------------------------------------------
import requests
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

df = st.session_state["df"]


# 4) Filter for Fantasyland
fantasyland_df = df[df["Land"] == "Fantasyland"]

#Filter: sort by wait times w/ all columns
fantasyland_df = fantasyland_df.sort_values(by="Wait Time Numeric", ascending=False)

#User filtering--------------------------------------------------------------------
st.write("### Filter by Attraction")

ride_options = fantasyland_df["Ride"].tolist()

selected_rides = st.multiselect(
    "Select attractions to display",
    ride_options,
    default=ride_options
    )

# Apply filter
filtered_df = fantasyland_df[
    fantasyland_df["Ride"].isin(selected_rides)
    ]

# -------------------------------------------------------------------

# 5) Display table
st.write("### Current Wait Times (min)")
#remove land feature, just keep ride and wait time.
#NEED to use filtered, to reflect user preferences
st.dataframe(filtered_df[["Ride", "Wait Time"]])

# 6) bar chart, again use filtered_df
fig = go.Figure(
    go.Bar(
        x=filtered_df["Ride"],
        y=filtered_df["Wait Time Numeric"],
        marker_color="#C1D4E3"
    )
)

fig.update_layout(
    xaxis_title="Ride",
    yaxis_title="Wait Time (min)",
    title="Attraction Wait Times"
)

st.plotly_chart(fig, use_container_width=True)

#--------------------------------------------------------------------


