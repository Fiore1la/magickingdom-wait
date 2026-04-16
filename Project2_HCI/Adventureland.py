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
st.title("Adventureland ⋆༺𓆩⚔︎☠︎︎⚔︎𓆪༻⋆")

st.markdown(
    """
    <div style="background-color:#f0f2f6; padding:10px 14px; border-radius:8px; border:1px solid #ccc;">
        <b>Welcome to Adventureland!</b><br><br>
        Tap into your sense of wonder as you journey through a world
        teeming with exotic and thrilling adventures!
    </div>
    """,
    unsafe_allow_html=True
)

#button widget#--------------------------------------------------------------------
if st.button("⬅ Back to Home 🏠"):
    st.switch_page("Home.py")
# --------------------------------------------------------------------


#API Call--------------------------------------------------------------------
import requests
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

df = st.session_state["df"]


# 4) Filter for Adventureland
adventureland_df = df[df["Land"] == "Adventureland"]

#Filter: sort by wait times w/ all columns
adventure_land = adventureland_df.sort_values(by="Wait Time Numeric", ascending=False)

#User filtering--------------------------------------------------------------------
st.write("### Filter by Attraction")

ride_options = adventureland_df["Ride"].tolist()

selected_rides = st.multiselect(
    "Select attractions to display",
    ride_options,
    default=ride_options
    )

# Apply filter
filtered_df = adventureland_df[
    adventureland_df["Ride"].isin(selected_rides)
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
        marker_color="#BEB4D6"
    )
)

fig.update_layout(
    xaxis_title="Ride",
    yaxis_title="Wait Time (min)",
    title="Attraction Wait Times"
)

st.plotly_chart(fig, use_container_width=True)

#--------------------------------------------------------------------


