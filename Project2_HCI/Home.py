import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import pydeck as pdk
import time
import os
import base64


#banner --------------------------------------------------------------------
def get_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

img_base64 = get_base64("fireworks_banner.png")

st.markdown(
    f"""
    <div style="position: relative; text-align: center;">
        <img src="data:image/png;base64,{img_base64}" 
             style="width: 100%; height: 230px; object-fit: cover;">

    <h1 style="
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            color: #F2F0EF;
            font-size: 48px;
            text-shadow: 2px 2px 6px black;
        ">
            Magic Kingdom Attraction Times
        </h1>
    </div>
    """,
    unsafe_allow_html=True
)

#--------------------------------------------------------------------


#background gradient --------------------------------------------------------------------

def get_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

img_base64 = get_base64("gradient3.avif")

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

st.info("Select a land on the map below to view its wait times.")


#map--------------------------------------------------------------------

from PIL import Image

# Load image
img = Image.open("magickingdom_map2.png")
img_width, img_height = img.size

# Land data and pin pixel loc
lands = [
    ("Tomorrowland", 795, 270,"tomorrowland"),
    ("Fantasyland", 440, 110, "fantasyland"),
    ("Frontierland", 260, 290, "Frontierland"),
    ("Liberty Square", 450, 320, "Liberty_Square"),
    ("Adventureland", 80, 595, "Adventureland"),
    ("Main Street, U.S.A.", 700, 595, "Main_Street")
]

x_coords = [l[1] for l in lands]
y_coords = [l[2] for l in lands]
labels = [l[0] for l in lands]


# Create figure
fig = go.Figure()

# map as background
fig.add_layout_image(
    dict(
        source=img,
        x=0,
        y=0,
        sizex=img_width,
        sizey=img_height,
        xref="x",
        yref="y",
        layer="below"
    )
)

#  axes to match image size
fig.update_xaxes(visible=False, range=[0, img_width])
fig.update_yaxes(visible=False, range=[img_height, 0])

# layout BEFORE displaying
fig.update_layout(
    margin=dict(l=0, r=0, t=0, b=0),
    height=670  # height of map image
)

fig.add_trace(go.Scatter(
    x=x_coords,
    y=y_coords,
    mode="markers",
    text=labels,
    hovertemplate="%{text}<extra></extra>",  # only show the label of land
    textposition="top center",
    marker=dict(size=12, color="purple")  # pin color
))

#clicking pin to take to new tabs--------------------------------------------------------------------

from streamlit_plotly_events import plotly_events

clicked = plotly_events(fig, click_event=True, override_height=670)

if clicked:
    idx = clicked[0]["pointIndex"]
    page = lands[idx][3]
    st.switch_page(f"pages/{page}.py")
#--------------------------------------------------------------------

#API--------------------------------------------------------------------
import requests
import pandas as pd
import streamlit as st

@st.cache_data
def load_data():
    url = "https://queue-times.com/parks/6/queue_times.json"
    response = requests.get(url)

    data = response.json()

    rides_data = []

    for land in data.get("lands", []):
        land_name = land.get("name")
        for ride in land.get("rides", []):
            rides_data.append({
                "Land": land_name,
                "Ride": ride.get("name"),
                "Wait Time": ride.get("wait_time"),
                "Wait Time Numeric": ride.get("wait_time")
            })

    return pd.DataFrame(rides_data)

df = load_data()
st.session_state["df"] = df
#End API--------------------------------------------------------------------


#---------------------------------------------------------------------------------
#Map Out Your Day--------------------------------------------------------------------

#Subheading--------------------------------------------------------------------
st.markdown("## Map Out Your Day 🗺️⏳")

#Info--------------------------------------------------------------------
st.info("Select your preferred attraction(s) sorted by land to generate a report of their wait times.")

#Land Selection--------------------------------------------------------------------
st.markdown("### Choose your Lands")

tomorrowland = st.checkbox("Adventureland")
fantasyland = st.checkbox("Fantasyland")
adventureland = st.checkbox("Frontierland")
frontierland = st.checkbox("Liberty Square")
liberty_square = st.checkbox("Main Street, U.S.A.")
main_street = st.checkbox("Tomorrowland")

# Collect selections
selected_lands = []
if tomorrowland:
    selected_lands.append("Adventureland")
if fantasyland:
    selected_lands.append("Fantasyland")
if adventureland:
    selected_lands.append("Frontierland")
if frontierland:
    selected_lands.append("Liberty Square")
if liberty_square:
    selected_lands.append("Main Street, U.S.A.")
if main_street:
    selected_lands.append("Tomorrowland")

#Attraction selection---------------------------------------------------
st.markdown("### Choose your Attractions")

selected_attractions = {}

for land in selected_lands:
    rides = df[df["Land"] == land]["Ride"].tolist()

    selected = st.multiselect(
        f"{land} Attractions",
        rides,
        key=land  ## !!
    )

    selected_attractions[land] = selected

#-------------------------------------------------------------------------------------------

all_selected_rides = []

for land, rides in selected_attractions.items():
    all_selected_rides.extend(rides)

# Filter dataframe to only selected rides
if all_selected_rides:
    selected_df = df[df["Ride"].isin(all_selected_rides)]

    # Sort by greatest (longest wait)
    selected_df = selected_df.sort_values(by="Wait Time Numeric", ascending=False)

# table---------------------------------------------------------------------------------
    st.markdown("### Your Selected Attractions")

    st.dataframe(selected_df[["Land", "Ride", "Wait Time"]])

#chart---------------------------------------------------------------------------------
    import plotly.graph_objects as go

    # color distinction
    land_colors = {
        "Tomorrowland": "#CCE8DB",
        "Fantasyland": "#C1D4E3",
        "Adventureland": "#BEB4D6",
        "Frontierland": "#FADAE2",
        "Liberty Square": "#F8B3CA",
        "Main Street, U.S.A.": "#F8B3CA"
    }

    selected_df["Color"] = selected_df["Land"].map(land_colors)

    selected_df["Label"] = selected_df["Ride"] + " (" + selected_df["Land"] + ")"


    for land, color in land_colors.items():
        land_df = selected_df[selected_df["Land"] == land]

    fig = go.Figure(
        go.Bar(
            x=selected_df["Label"],
            y=selected_df["Wait Time Numeric"],
            marker=dict(
                 color=selected_df["Color"],  # per-bar colors
            )
        )
    )

    fig.update_layout(
        xaxis_title="Ride",
        yaxis_title="Wait Time (min)",
        title="Selected Attraction(s) Wait Times",

        barmode = "group"
    )
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Please select at least one attraction to see the chart and table.")
#---------------------------------------------------------------------------------
#---------------------------------------------------------------------------------

#create report--------------------------------------------------------------------
if "reports" not in st.session_state:
    st.session_state["reports"] = []

report_name = st.text_input("Report Name", "My Plan")

if st.button("Add to Reports"):

    if not selected_lands:
        st.error("Please select at least one land before creating a report.")

    elif not any(selected_attractions.values()):
        st.error("Please select at least one attraction before creating a report.")


    else:
        st.session_state["reports"].append({
            "name": report_name,
            "df": selected_df.copy()
        })
        st.success("Report saved!")