import pandas as pd
import plotly.graph_objects as go
import os
import webbrowser

# ----------------------------
# USER CONFIG
# ----------------------------
CSV_FILE = "adclog.csv"   # path to your Saleae exported CSV
OUT_HTML = "waveform_from_binary.html"
# ----------------------------

# Load CSV
df = pd.read_csv(CSV_FILE)

# Columns
time_col = "start_time"
binary_col = "binary_data"

# Convert binary string to integer safely
def bin_to_int(bstr):
    bstr = str(bstr)         # ensure string
    if bstr.startswith("0b"):  # remove 0b if present
        bstr = bstr[2:]
    return int(bstr, 2)

df['analog_value_int'] = df[binary_col].apply(bin_to_int)

# Create Plotly figure
fig = go.Figure()
fig.add_trace(go.Scatter(
    x=df[time_col],
    y=df['analog_value_int'],
    mode="lines+markers",
    name="Analog Value"
))

fig.update_layout(
    title="Waveform from binary_data",
    xaxis_title="Time (s)",
    yaxis_title="Analog Value (0–255)",
    hovermode="x unified",
    margin=dict(l=60, r=30, t=60, b=60),
)

# Add range slider for zoom + pan
fig.update_xaxes(
    rangeslider=dict(visible=True),
    rangeselector=dict(
        buttons=list([
            dict(count=1, label="1s", step="second", stepmode="backward"),
            dict(count=10, label="10s", step="second", stepmode="backward"),
            dict(count=1, label="1m", step="minute", stepmode="backward"),
            dict(step="all")
        ])
    )
)

# Write HTML file
fig.write_html(OUT_HTML, full_html=True, include_plotlyjs="cdn")
print("Interactive waveform written to:", OUT_HTML)

# Open in default browser
webbrowser.open("file://" + os.path.realpath(OUT_HTML))
