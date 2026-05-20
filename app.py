import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="ASEAN Carbon Price Tracker", layout="wide")

st.markdown("""
<style>
  .block-container { padding-top: 2rem; padding-bottom: 2rem; max-width: 1100px; }
  .iea-topbar { border-top: 3px solid #003f6b; padding-top: 1rem; margin-bottom: 1.5rem; }
  .iea-kicker { font-size: 11px; font-weight: 600; color: #003f6b; text-transform: uppercase; letter-spacing: 0.1em; margin: 0 0 4px; }
    .iea-title  { font-size: 38px; font-weight: 700; color: #0f172a; margin: 0 0 6px; display: block; }  .iea-meta   { font-size: 12px; color: #64748b; margin: 0; }
  .metric-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 1px; background: #e2e8f0; border: 1px solid #e2e8f0; margin-bottom: 0.5rem; }
  .metric-card { background: #faf9f7; padding: 16px 18px; }
  .metric-country { font-size: 11px; font-weight: 600; color: #003f6b; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 8px; display: flex; align-items: center; gap: 6px; }
  .metric-dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; flex-shrink: 0; }
  .metric-value { font-size: 26px; font-weight: 600; color: #0f172a; margin-bottom: 2px; }
  .metric-unit  { font-size: 11px; color: #94a3b8; }
  .metric-native { font-size: 11px; color: #64748b; margin-top: 2px; }
  .metric-delta { font-size: 11px; margin-top: 5px; }
  .up   { color: #166534; }
  .down { color: #991b1b; }
  .section-label { font-size: 11px; font-weight: 600; color: #003f6b; text-transform: uppercase; letter-spacing: 0.08em; margin: 0 0 8px; }
  .note-box { background: #f8fafc; border-left: 3px solid #003f6b; padding: 8px 12px; font-size: 12px; color: #64748b; margin-bottom: 1rem; line-height: 1.6; }
  .opex-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 10px; margin-bottom: 12px; }
  .opex-cell { background: #faf9f7; border: 0.5px solid #e2e8f0; border-radius: 6px; padding: 14px 16px; text-align: center; }
  .opex-cell.hl { background: #eff6ff; border: 2px solid #003f6b; }
  .opex-year { font-size: 11px; color: #64748b; margin-bottom: 6px; }
  .opex-val  { font-size: 22px; font-weight: 600; color: #0f172a; }
  .opex-sub  { font-size: 10px; color: #94a3b8; margin-top: 3px; }
  .opex-cell.hl .opex-year { color: #003f6b; font-weight: 600; }
  .opex-cell.hl .opex-val  { color: #003f6b; }
  .opex-cell.hl .opex-sub  { color: #003f6b; }
  .insight-box { background: #eff6ff; border: 0.5px solid #bfdbfe; padding: 12px 16px; font-size: 13px; color: #1e40af; border-radius: 2px; margin-top: 10px; line-height: 1.6; }
  .modebar { display: none !important; }
  [data-testid="stMetricValue"] { font-size: 1.4rem !important; }
  [data-testid="stMetricLabel"] { font-size: 0.7rem !important; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; color: #003f6b; }
</style>
""", unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="iea-topbar">

<h1 class="iea-title">Carbon markets · APAC tracker</h1>
    <p class="iea-meta">World Bank Carbon Pricing Dashboard · Prices in local currency and USD equivalent · Dataset vintage: April 2025 · Last reviewed: May 2026</p></div>
""", unsafe_allow_html=True)

# ── Load data ──────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    gen   = pd.read_excel("carbon_pricing_data.xlsx", sheet_name="Compliance_Gen Info", header=4)
    price = pd.read_excel("carbon_pricing_data.xlsx", sheet_name="Compliance_Price",    header=1)
    return gen, price

df, df_price = load_data()

ids    = ["Tax_SG","ETS_EU","ETS_KR","ETS_CN"]
labels = {"Tax_SG":"Singapore carbon tax","ETS_EU":"EU ETS","ETS_KR":"Korea ETS","ETS_CN":"China national ETS"}
colors = {"Singapore carbon tax":"#003f6b","EU ETS":"#0e7490","Korea ETS":"#b45309","China national ETS":"#9f1239"}

subset = df[df["Unique ID"].isin(ids)][["Unique ID",2020,2021,2022,2023,2024,2025]].copy()
subset = subset.rename(columns={"Unique ID":"ID",2020:"2020",2021:"2021",2022:"2022",
                                 2023:"2023",2024:"2024",2025:"2025"})
subset["Label"] = subset["ID"].map(labels)

# Helper functions:
def get(iid, yr):
    match = subset[subset["ID"]==iid]
    if match.empty or yr not in match.columns:
        return 0.0
    val = match[yr].values[0]
    result = pd.to_numeric(val, errors="coerce")
    return round(result, 2) if not pd.isna(result) else 0.0

# Calculates the year-on-year percentage change:
def delta_str(p25, p24):
    if p24 and p24 != 0:
        d     = round((p25-p24)/p24*100, 1)
        arrow = "↑" if d >= 0 else "↓"
        cls   = "up" if d >= 0 else "down"
        return f'<span class="metric-delta {cls}">{arrow} {d:+.1f}% from 2024</span>'
    return ""

sg25=get("Tax_SG","2025"); sg24=get("Tax_SG","2024")
eu25=get("ETS_EU","2025"); eu24=get("ETS_EU","2024")
kr25=get("ETS_KR","2025"); kr24=get("ETS_KR","2024")
cn25=get("ETS_CN","2025"); cn24=get("ETS_CN","2024")

# ── Metric cards ───────────────────────────────────────────────────────────────
st.markdown('<p class="section-label">Latest available prices (2025) · 2026 data pending </p>', unsafe_allow_html=True)
st.markdown(f"""
<div class="metric-grid">
  <div class="metric-card">
    <div class="metric-country"><span class="metric-dot" style="background:#003f6b;"></span>🇸🇬 Singapore</div>
    <div class="metric-value">SGD 45</div>
    <div class="metric-unit">SGD / tCO₂e (statutory rate)</div>
    <div class="metric-native">~ USD 33 at spot rates</div>
    {delta_str(sg25,sg24)}
  </div>
  <div class="metric-card">
    <div class="metric-country"><span class="metric-dot" style="background:#0e7490;"></span>🇪🇺 EU ETS</div>
    <div class="metric-value">EUR 65</div>
    <div class="metric-unit">EUR / tCO₂e (market price)</div>
    <div class="metric-native">~ USD {eu25} at spot rates</div>
    {delta_str(eu25,eu24)}
  </div>
  <div class="metric-card">
    <div class="metric-country"><span class="metric-dot" style="background:#b45309;"></span>🇰🇷 Korea ETS</div>
    <div class="metric-value">KRW 8,500</div>
    <div class="metric-unit">KRW / tCO₂e (market price)</div>
    <div class="metric-native">~ USD {kr25} at spot rates</div>
    {delta_str(kr25,kr24)}
  </div>
  <div class="metric-card">
    <div class="metric-country"><span class="metric-dot" style="background:#9f1239;"></span>🇨🇳 China ETS</div>
    <div class="metric-value">CNY 91</div>
    <div class="metric-unit">CNY / tCO₂e (market price)</div>
    <div class="metric-native">~ USD {cn25} at spot rates</div>
    {delta_str(cn25,cn24)}
  </div>
</div>
<div class="note-box">
  Singapore's statutory rate is SGD 45/tCO₂e (~ USD 33 at today's spot rate).
  The World Bank dataset records USD {sg25} — the effective average rate paid across all covered
  facilities after exemptions. The OPEX modeller uses the full SGD statutory rate,
  which is the correct basis for a fully exposed industrial facility with no offsets applied.
</div>
""", unsafe_allow_html=True)

st.divider()

with st.expander("📖 How to use this tracker — worked example"):
    st.markdown("""
    ### What this tracker does
    This dashboard has two parts — a **price comparison section** (top) and an 
    **OPEX modeller** (bottom). The price section shows you where carbon prices 
    are today and where they've been. The modeller shows you what those prices 
    mean for a real facility's costs — and what you can do about it.

    ---

    ### Worked example — Jurong Island petrochemical facility

    Let's say you manage a mid-sized petrochemical facility on Jurong Island. 
    Your annual direct emissions are **200,000 tCO₂e** — above Singapore's 
    25,000 tCO₂e threshold, so you pay the full carbon tax.

    **Step 1 — Set your emissions**

    Move the **Annual emissions slider** to 200,000 tCO₂e.

    The three cards on the right immediately update:
    - 2024 liability: **SGD 5.0M** (at SGD 25/t)
    - 2026 liability: **SGD 9.0M** (at SGD 45/t — what you pay right now)
    - 2030 liability: **SGD 16.0M** (at SGD 80/t — legislated)

    That's a **+SGD 11M/year increase** between 2024 and 2030. This is the 
    number your CFO needs to see.

    ---

    **Step 2 — Apply ICC offsets**

    Singapore allows you to offset up to 5% of your taxable emissions using 
    verified international carbon credits (Gold Standard or Verra projects).

    Move the **Credit offset slider** to 5%.

    Your taxable emissions drop to **190,000 tCO₂e**. The liability cards 
    update accordingly — small reduction, but it's the cheapest lever available 
    today if credit prices are below the tax rate.

    Now adjust the **ICC credit market price slider**. At USD 25/t credits 
    vs SGD 45/t tax (≈ USD 33), you're saving roughly USD 8 per tonne on 
    10,000 tonnes — a clear arbitrage. Slide the credit price up toward 
    USD 45 and watch the net saving shrink. This models the real risk: 
    credit prices are rising, and this window won't stay open forever.

    ---

    **Step 3 — Model your decarbonisation levers**

    Scroll down to the decarbonisation section. Three sliders let you model 
    different interventions:

    **Energy efficiency** — your facility has ageing heat exchangers and 
    suboptimal steam scheduling. An engineering audit suggests 12% reduction 
    is achievable within 18 months. Set the slider to 12%. The 2030 liability 
    card updates — you've cut SGD 1.9M/year off your exposure, and the 
    efficiency investment likely pays back within 2-3 years from energy savings 
    alone.

    **ICC offsets** — set to 5% (maximum allowed). At current credit prices 
    the arbitrage is positive. Watch the net saving card update as you move 
    the ICC credit price slider — this is your sensitivity analysis on 
    credit market risk.

    **Electrification + solar** — your facility has three gas boilers used 
    for low-temperature heating (below 200°C). These can be electrified and 
    powered by a rooftop solar installation. Estimated Scope 1 reduction: 6%. 
    Set the slider to 6%. Note: this only reduces your carbon tax liability 
    because you're replacing Scope 1 gas combustion — not just buying 
    green electricity.

    The **combined impact box** at the bottom updates live. With all three 
    levers applied you've reduced your 2030 liability from SGD 16M to 
    roughly SGD 9.5M — a **40% reduction** in carbon tax exposure, with 
    a clear priority order for where to invest first.

    ---

    **Step 4 — Compare against global peers**

    Scroll back up. Your SGD 45 tax (≈ USD 33 at spot rates) sits between 
    the EU ETS (USD 70) and China's ETS (USD 12). This context matters — 
    Singapore's price is rising faster than Korea and China on a percentage 
    basis, and is on a legislated path to close the gap with Europe by 2030.

    Use the **Full dataset explorer** at the bottom to add any country or 
    instrument — compare Singapore's trajectory against Canada's carbon tax 
    (one of the world's most aggressive), or Sweden's (the highest in the world 
    at USD 130+/t, introduced in 1991).

    ---

    **What this tells you**

    Carbon pricing is no longer just a compliance cost — it's a strategic 
    variable. The facility that models its exposure now, identifies its 
    cheapest abatement levers, and locks in ICC credits while the arbitrage 
    exists will be significantly better positioned than one that waits until 
    2030 to act.

    That's what this tracker is for.
    """)

# ── Trend + comparison ─────────────────────────────────────────────────────────
# What melt does: Transforms a wide table into a long table
melted = subset.melt(id_vars=["ID","Label"], var_name="Year", value_name="Price")
melted["Price"] = pd.to_numeric(melted["Price"], errors="coerce")

col1, col2 = st.columns([3,2])

with col1:
    st.markdown('<p class="section-label">Price trends, 2020-2025 · USD equiv./tCO₂e</p>', unsafe_allow_html=True)
    fig1 = px.line(melted, x="Year", y="Price", color="Label",
                   markers=True, color_discrete_map=colors)
    fig1.update_layout(
        height=360,
        plot_bgcolor="#ffffff", paper_bgcolor="#ffffff",
        font_color="#0f172a", font_size=12,
        legend=dict(title="", orientation="h", y=-0.22, x=0),
        yaxis=dict(title="USD equiv. / tCO₂e", gridcolor="#e2e8f0",
                   zeroline=False, range=[0, 110]),
        xaxis=dict(title="", gridcolor="#e2e8f0"),
        margin=dict(l=10,r=10,t=10,b=60)
    )
    fig1.update_traces(line=dict(width=2), marker=dict(size=5))
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.markdown('<p class="section-label">2025 comparison · USD equiv./tCO₂e</p>', unsafe_allow_html=True)
    spot = pd.DataFrame({
        "Label": ["EU ETS","Singapore","China national ETS","Korea ETS"],
        "USD":   [eu25, sg25, cn25, kr25]
    }).sort_values("USD", ascending=True)
    color_map2 = {
        "Singapore":"#003f6b","EU ETS":"#0e7490",
        "Korea ETS":"#b45309","China national ETS":"#9f1239"
    }
    fig2 = px.bar(spot, x="USD", y="Label", orientation="h",
                  color="Label", color_discrete_map=color_map2, text="USD")
    fig2.update_traces(
        texttemplate="$%{text:.1f}",
        textposition="outside",
        cliponaxis=False
    )
    fig2.update_layout(
        height=360,
        plot_bgcolor="#ffffff", paper_bgcolor="#ffffff",
        font_color="#0f172a", font_size=12, showlegend=False,
        xaxis=dict(title="USD equiv. / tCO₂e", gridcolor="#e2e8f0", range=[0, 95]),
        yaxis=dict(
            title="",
            categoryorder="total ascending",
            tickfont=dict(size=13)
        ),
        bargap=0.35,
        margin=dict(l=10,r=80,t=10,b=60)
    )
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ── EU ETS historical price ────────────────────────────────────────────────────
st.markdown('<p class="section-label">EU ETS historical price, 2005-2025 · USD/tCO₂e</p>', unsafe_allow_html=True)
st.caption("Source: World Bank Compliance_Price tab")

try:
    eu_row   = df_price[df_price["Unique ID"]=="ETS_EU"]
    yr_cols  = [c for c in df_price.columns
                if isinstance(c,(int,float)) and 2005 <= float(c) <= 2025]
    eu_vals  = pd.to_numeric(eu_row[yr_cols].iloc[0], errors="coerce")
    eu_years = [str(int(float(y))) for y in yr_cols]

    fig_eu = go.Figure()
    fig_eu.add_trace(go.Scatter(
        x=eu_years, y=eu_vals.values,
        mode="lines+markers",
        line=dict(color="#0e7490", width=2.5),
        marker=dict(size=5),
        fill="tozeroy",
        fillcolor="rgba(14,116,144,0.08)"
    ))
    fig_eu.update_layout(
        height=280,
        plot_bgcolor="#ffffff", paper_bgcolor="#ffffff",
        font_color="#0f172a", font_size=12, showlegend=False,
        yaxis=dict(title="USD / tCO₂e", gridcolor="#e2e8f0",
                   zeroline=False, range=[0, 110]),
        xaxis=dict(title="", gridcolor="#e2e8f0"),
        margin=dict(l=10,r=10,t=10,b=20)
    )
    st.plotly_chart(fig_eu, use_container_width=True)
except Exception as e:
    st.caption(f"EU ETS price chart unavailable: {e}")

st.divider()

# ── SG trajectory ──────────────────────────────────────────────────────────────
st.markdown('<p class="section-label">Singapore carbon tax trajectory · SGD/tCO₂e (legislated)</p>', unsafe_allow_html=True)
st.caption("SGD 80 by 2030 = approx. USD 58-60 at current exchange rates")

sg_traj = pd.DataFrame({
    "Year":      ["2019","2020","2021","2022","2023","2024","2025","2026","2027","2028","2029","2030"],
    "SGD/tCO₂e": [5, 5, 5, 5, 25, 45, 45, 45, 50, 50, 50, 80],
    "Type":      ["Actual","Actual","Actual","Actual","Actual","Actual","Actual","Actual","Legislated","Legislated","Legislated","Legislated"]
})
fig3 = px.bar(sg_traj, x="Year", y="SGD/tCO₂e", color="Type",
              color_discrete_map={"Actual":"#003f6b","Legislated":"#93c5fd"},
              text="SGD/tCO₂e")
fig3.update_traces(textposition="outside", cliponaxis=False)
fig3.update_layout(
    height=300,
    plot_bgcolor="#ffffff", paper_bgcolor="#ffffff",
    font_color="#0f172a", font_size=12,
    legend=dict(title="", orientation="h", y=-0.28),
    yaxis=dict(title="SGD / tCO₂e", gridcolor="#e2e8f0",
               zeroline=False, range=[0,95]),
    xaxis=dict(title=""),
    margin=dict(l=10,r=10,t=20,b=50)
)
st.plotly_chart(fig3, use_container_width=True)

st.divider()

# ── OPEX modeller ──────────────────────────────────────────────────────────────
st.markdown('<p class="section-label">Industrial facility OPEX modeller - SG carbon tax impact</p>', unsafe_allow_html=True)

col_a, col_b = st.columns(2)

# Slider: renders the interactive control and returns the current value

with col_a:
    emissions = st.slider(
        "Annual emissions (tCO₂e/year)",
        min_value=25000, max_value=500000,
        value=150000, step=5000, format="%d"
    )
    offset_pct = st.slider(
        "Credit offset (%)",
        min_value=0, max_value=5, value=0, step=1,
        help="Singapore allows up to 5% of taxable emissions to be offset with international carbon credits"
    )
    icc_price = st.slider(
        "ICC credit market price (USD/t)",
        min_value=0, max_value=80, value=25, step=1,
        help="Market price of Gold Standard/Verra credits eligible under Singapore's ICC framework"
    )
    taxable = emissions * (1 - offset_pct / 100)
    st.caption(f"Taxable after offset: **{int(taxable):,} tCO₂e** · Max offset: 5% under ICC framework")

taxable  = emissions * (1 - offset_pct / 100)
l24      = round(taxable * 25  / 1e6, 2)
l26      = round(taxable * 45  / 1e6, 2)
l30      = round(taxable * 80  / 1e6, 2)
delta_abs = round(l30 - l24, 2)
delta_pct = round((l30 - l24) / l24 * 100) if l24 > 0 else 0

with col_b:
    st.markdown(f"""
    <div class="opex-grid">
      <div class="opex-cell">
        <div class="opex-year">2024 ($25/t)</div>
        <div class="opex-val">SGD {l24}M</div>
        <div class="opex-sub">annual liability</div>
      </div>
      <div class="opex-cell hl">
        <div class="opex-year">2026 ($45/t) </div>
        <div class="opex-val">SGD {l26}M</div>
        <div class="opex-sub">current statutory rate</div>
      </div>
      <div class="opex-cell">
        <div class="opex-year">2030 ($80/t)</div>
        <div class="opex-val">SGD {l30}M</div>
        <div class="opex-sub">projected liability</div>
      </div>
    </div>
    <div class="insight-box">
      OPEX increase 2024 - 2030: <strong>+SGD {delta_abs}M/year ({delta_pct:+d}%)</strong><br>
      <span style="font-size:12px; opacity:0.85;">
        Liability in SGD — the currency facilities are actually taxed in under Singapore's CPA.
      </span>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ── Decarbonisation levers ─────────────────────────────────────────────────────

# ── Decarbonisation options ────────────────────────────────────────────────────
st.markdown('<p class="section-label">Decarbonisation levers - impact on 2030 liability</p>', 
            unsafe_allow_html=True)
st.caption("Adjust levers below to model different decarbonisation scenarios for your facility.")

col_l1, col_l2, col_l3 = st.columns(3)
with col_l1:
    eff_pct = st.slider("Energy efficiency reduction (%)", 
                        min_value=0, max_value=30, value=15, step=1,
                        help="Typical range: 10-20% through process optimisation and heat recovery")
with col_l2:
    solar_pct = st.slider("Electrification + solar - Scope 1 reduction (%)",
                          min_value=0, max_value=20, value=8, step=1,
                          help="Electrify gas boilers powered by on-site solar. Reduces direct Scope 1 emissions.")
with col_l3:
    icc_offset = st.slider("ICC offset applied (%)",
                           min_value=0, max_value=5, value=5, step=1,
                           help="Capped at 5% of taxable emissions under Singapore's ICC framework")

base_2030    = round(taxable * 80 / 1e6, 2)
eff_saving   = round(taxable * (eff_pct/100) * 80 / 1e6, 2)
eff_2030     = round(base_2030 - eff_saving, 2)
icc_tco2     = int(taxable * (icc_offset/100))
icc_tax_save = round(icc_tco2 * 80 / 1e6, 2)
icc_cost     = round(icc_tco2 * icc_price / 1e6, 2)
icc_net      = round(icc_tax_save - icc_cost, 2)
solar_saving = round(taxable * (solar_pct/100) * 80 / 1e6, 2)
combined     = round(max(base_2030 - eff_saving - icc_tax_save - solar_saving, 0), 2)
combined_pct = round(((base_2030 - combined) / base_2030) * 100) if base_2030 > 0 else 0

col_d1, col_d2, col_d3 = st.columns(3)

with col_d1:
    st.markdown(f"""
    <div class="opex-cell" style="text-align:left; padding:16px 18px; height:100%;">
      <div class="opex-year">Energy efficiency · {eff_pct}% reduction</div>
      <div class="opex-val" style="color:#166534;">SGD {eff_2030}M</div>
      <div class="opex-sub" style="color:#166534;">2030 liability (saves SGD {eff_saving}M/yr)</div>
      <div style="margin-top:10px; font-size:12px; color:#64748b; line-height:1.6;">
        Process optimisation and heat recovery. Lowest cost lever — energy savings
        typically offset capex within 2-3 years.
      </div>
    </div>
    """, unsafe_allow_html=True)

with col_d2:
    st.markdown(f"""
    <div class="opex-cell" style="text-align:left; padding:16px 18px; height:100%;">
      <div class="opex-year">ICC offsets · {icc_offset}% · USD {icc_price}/t</div>
      <div class="opex-val" style="color:#166534;">SGD {icc_net}M</div>
      <div class="opex-sub" style="color:#166534;">net saving per year</div>
      <div style="margin-top:10px; font-size:12px; color:#64748b; line-height:1.6;">
        Buy credits at USD {icc_price}/t, avoid SGD 80/t tax.
        Adjust the ICC price slider above to model different market conditions.
      </div>
    </div>
    """, unsafe_allow_html=True)

with col_d3:
    st.markdown(f"""
    <div class="opex-cell" style="text-align:left; padding:16px 18px; height:100%;">
      <div class="opex-year">Electrification + solar · {solar_pct}% Scope 1</div>
      <div class="opex-val" style="color:#166534;">SGD {solar_saving}M</div>
      <div class="opex-sub" style="color:#166534;">annual liability reduction</div>
      <div style="margin-top:10px; font-size:12px; color:#64748b; line-height:1.6;">
        Electrify gas boilers and low-temp processes, powered by on-site solar.
        Reduces direct Scope 1 emissions — the basis for Singapore's carbon tax under the CPA.
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown(f"""
<div class="insight-box" style="margin-top:12px;">
  Apply all three levers: 2030 liability falls from <strong>SGD {base_2030}M</strong> to
  <strong>SGD {combined}M</strong> — a <strong>{combined_pct}% reduction</strong> in carbon 
  tax exposure. Fuel switching and CCUS offer further upside but require facility-specific 
  capex modelling.
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='margin-top:2rem;'></div>", unsafe_allow_html=True)

# ── Country explorer ───────────────────────────────────────────────────────────
st.markdown('<p class="section-label">Full dataset explorer</p>', unsafe_allow_html=True)
st.caption("Compare any instrument in the World Bank dataset · USD equivalent prices")

all_ids  = df["Unique ID"].dropna().tolist()
selected = st.multiselect(
    "Add instruments to compare",
    options=all_ids,
    default=["Tax_SG","ETS_EU"]
)

if selected:
    exp = df[df["Unique ID"].isin(selected)][
        ["Unique ID",2020,2021,2022,2023,2024,2025]
    ].copy()
    exp = exp.rename(columns={"Unique ID":"ID",2020:"2020",2021:"2021",
                               2022:"2022",2023:"2023",2024:"2024",2025:"2025"})
    exp_melted = exp.melt(id_vars=["ID"], var_name="Year", value_name="Price")
    exp_melted["Price"] = pd.to_numeric(exp_melted["Price"], errors="coerce")
    fig5 = px.line(exp_melted, x="Year", y="Price", color="ID", markers=True)
    fig5.update_layout(
        height=360,
        plot_bgcolor="#ffffff", paper_bgcolor="#ffffff",
        font_size=12,
        legend=dict(title="", orientation="h", y=-0.25),
        yaxis=dict(title="USD equiv. / tCO₂e", gridcolor="#e2e8f0",
                   zeroline=False),
        xaxis=dict(title=""),
        margin=dict(l=10,r=10,t=10,b=60)
    )
    fig5.update_traces(line=dict(width=2), marker=dict(size=5))
    st.plotly_chart(fig5, use_container_width=True)

st.divider()

# ── Raw data ───────────────────────────────────────────────────────────────────
with st.expander("View raw data"):
    display = subset[["Label","2020","2021","2022","2023","2024","2025"]].copy()
    for col in ["2020","2021","2022","2023","2024","2025"]:
        display[col] = pd.to_numeric(display[col], errors="coerce").round(2)
    st.dataframe(display, use_container_width=True)

st.caption("Data: World Bank Carbon Pricing Dashboard · Built with Streamlit · Chaitanya Dongare, 2026")
