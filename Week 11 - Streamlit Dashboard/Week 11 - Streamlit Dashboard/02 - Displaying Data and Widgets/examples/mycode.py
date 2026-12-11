import streamlit as st
import pandas as pd
data = {
    "Device": ["laptop", "phone", "tablet", "router"],
    "Status": ["Online", "Online", "Offline", "Online"],
    "CPU": [45, 20, 85, 60],
}
df = pd.DataFrame(data)
st.dataframe(df)
count = (df["Status"] == "Offline").sum()
st.metric("Flagged devices", f"{count}")
if count == 0:
    st.success("devices are online")
else:
    st.warning(f"{count} devices need attention.")

threshold = st.slider("Minimum CPU Usage", 0, 100, 50)
filter = df[df["CPU"] > threshold]
st.dataframe(filter)
search = st.text_input("Search device name")
filtered= df[df["Device"].str.contains(search, case=False, na=False)]
st.dataframe(filtered)


options = ["all"] + sorted(df["Status"].unique())
chosen = st.selectbox("Status", options)
min = st.slider("Minimum CPU (%)", 0, 100, 30)
if chosen == "all":
    filtered     = df[df["CPU"] >= min]
else:
    filtered = df[(df["Status"] == chosen) & (df["CPU"] >= min)]
st.metric("Matching devices", len(filtered))
st.dataframe(filtered)