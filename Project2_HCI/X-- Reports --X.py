import streamlit as st
import base64

#background--------------------------------------------------------------------

def get_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

img_base64 = get_base64("gradient8.avif")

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

st.title("Saved Reports")

reports = st.session_state.get("reports", [])

if not reports:
    st.info("No reports saved yet.")
else:
    for i, report in enumerate(reports):
        st.subheader(report["name"])

        df = report["df"]

        st.dataframe(df[["Land", "Ride", "Wait Time"]])

        # Optional: chart
        import plotly.graph_objects as go

        fig = go.Figure(
            go.Bar(
                x=df["Ride"],
                y=df["Wait Time Numeric"],
                marker=dict(color=df["Color"])  # reuse stored colors
            )
        )
        st.plotly_chart(fig, use_container_width=True)

        notes = st.text_area(
            "Notes (automatically saved)",
            value=report.get("notes", ""),  # keeps saved notes
            placeholder=f"What do you think about {report['name']}?",
            key=f"notes_{i}"
        )
        st.session_state["reports"][i]["notes"] = notes



        if st.button(f"Delete Report #{i}", key=f"delete_{i}"):
            st.session_state["reports"].pop(i)
            st.rerun()

        st.markdown("---")