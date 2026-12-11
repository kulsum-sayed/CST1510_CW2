import streamlit as st
col1, col2 = st.columns(2)
col1.metric("online", 42)
col2.metric("offline", 5)
import pandas as pd
st.set_page_config(page_title="system")
df = pd.DataFrame(
    {"cpu": [35, 72, 50]},
    index=["1", "2", "3"],
)
st.bar_chart(df)
st.button("button", key="1")
st.button("button", key="2")
import time
@st.cache_data
def get_scores(n):
    time.sleep(2)
    return pd.DataFrame({"cpu": range(1, n + 1), "score": [85] * n})
data = get_scores(5)
st.dataframe(data)
import time
import pandas as pd
import streamlit as st

@st.cache_data
def load_devices():
    time.sleep(1)
    return pd.DataFrame({
        "Device": ["laptop", "phone", "tablet", "router"],
        "Status": ["online", "online", "offline", "online"],
    })
df = load_devices()
chosen = st.sidebar.selectbox("Status ", ["all", "online", "offline"])
filtered = df if chosen == "all" else df[df["Status"] == chosen]
left, right = st.columns(2)
left.metric("online", (df["Status"] == "online").sum())
right.metric("offline", (df["Status"] == "offline").sum())
st.dataframe(filtered)