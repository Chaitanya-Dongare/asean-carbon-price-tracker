# ASEAN Carbon Price Tracker — User Guide

## What this tracker is for

Carbon pricing is no longer just a compliance cost — it's a strategic variable 
on the P&L. This tracker has two purposes:

1. **Price comparison** — where carbon prices are today across APAC, 
   where they've been, and where Singapore is legislated to go
2. **Exposure modelling** — what those prices mean for a real facility's 
   costs, and what interventions reduce that exposure

---

## Worked example — Jurong Island petrochemical facility

To understand every section of the tracker, follow this example from top 
to bottom. The facility: a mid-sized petrochemical plant on Jurong Island, 
annual direct emissions of 200,000 tCO₂e, fully liable under Singapore's 
Carbon Pricing Act.

---

### Step 1 — Read the metric cards

The four cards at the top show current carbon prices across Singapore, 
EU ETS, Korea, and China.

For Singapore, you'll see two numbers:
- **SGD 45** — the statutory rate. What the law says your facility pays 
  per tonne of CO₂e emitted.
- **~ USD 33** — the spot rate equivalent. What SGD 45 translates to 
  in USD at today's exchange rate.

The World Bank dataset records a lower USD figure (~USD 18.6). This is 
the **effective rate** — the average paid across all covered facilities 
after exemptions and partial-year rates, converted using the annual 
average exchange rate. A fully exposed facility with no offsets pays 
the full SGD 45.

**What to look for:** Singapore's price sits between EU ETS (~USD 70) 
and China (~USD 12). It's rising faster than Korea and China on a 
percentage basis and is on a legislated path toward Europe's level by 2030.

---

### Step 2 — Read the trend chart

The line chart shows USD-equivalent prices from 2020 to 2025 for all 
four instruments.

**EU ETS (green line):** Volatile market price. Peaked at USD 96 in 2023 
driven by the Ukraine energy crisis and supply tightening, now settling 
around USD 70.

**Singapore (navy line):** Flat from 2020-2023 at ~USD 3.5 (SGD 5 tax), 
then a step-change jump in 2024 when the tax increased to SGD 25. 
The next step-change comes in 2026 with SGD 45.

**Korea and China:** Low and relatively stable. Both ETSs have structural 
oversupply issues that keep prices depressed.

**The insight:** Singapore's price is rising faster than any other APAC 
instrument on a percentage basis. The step-change pattern (flat then jump) 
is characteristic of a legislated tax — unlike the daily volatility of 
a market-based ETS.

---

### Step 3 — Read the Singapore trajectory chart

This bar chart shows Singapore's full legislated carbon tax path from 
2019 to 2030.

- **Navy bars** — rates already in effect (Actual)
- **Light blue bars** — rates set by law but not yet reached (Legislated)

| Year | Rate (SGD/tCO₂e) | USD equivalent |
|------|-----------------|----------------|
| 2019-2023 | 5 | ~3.5 |
| 2024-2025 | 25 | ~18 |
| 2026-2026 | 45 | ~33 |
| 2027-2029 | 50 | ~37 |
| 2030 | 80 | ~58-60 |

For your 200,000 tCO₂e facility, this is a liability schedule — 
you know exactly what you'll owe per tonne in each future year. 
The uncertainty isn't the price. It's your own emissions trajectory.

---

### Step 4 — Use the OPEX modeller

This is the core analytical tool. Three sliders drive everything.

**Slider 1 — Annual emissions**

Set to **200,000 tCO₂e** (your facility).

The three cards on the right immediately update:

| Year | Rate | Annual liability |
|------|------|-----------------|
| 2024 | SGD 25/t | SGD 5.0M |
| 2026 | SGD 45/t | SGD 9.0M |
| 2030 | SGD 80/t | SGD 16.0M |

The insight box shows: **+SGD 11M/year between 2024 and 2030 (+220%).**
This is the number that goes into board papers and investment committee 
presentations.

---

**Slider 2 — Credit offset (%)**

Singapore's Carbon Pricing Act allows facilities to offset up to **5%** 
of taxable emissions using verified international carbon credits 
(Verra VCS or Gold Standard projects approved under Singapore's 
ICC framework).

Set to **5%**.

Taxable emissions drop from 200,000 to 190,000 tCO₂e. The liability 
cards update accordingly.

---

**Slider 3 — ICC credit market price (USD/t)**

This is what you'd pay to buy the offset credits on the voluntary 
carbon market. Current range for high-quality eligible credits: 
USD 15-40/t depending on project type and vintage.

**The arbitrage calculation:**
- Tax avoided per tonne at SGD 80 (2030): ~USD 58
- Credit cost per tonne: USD 25 (default)
- Net saving per tonne: ~USD 33
- At 5% of 200,000 tCO₂e = 10,000 tonnes offset
- **Net annual saving: ~USD 330,000**

Now slide the ICC price up to USD 55. The net saving shrinks 
significantly. This is the sensitivity analysis — credit prices 
are rising, and this arbitrage window won't stay open indefinitely.

**Key policy point:** Only credits with corresponding adjustments 
under Article 6.2 of the Paris Agreement are eligible for Singapore's 
ICC framework. This excludes many older Verra credits. 
Check Singapore's approved list before purchasing.

---

### Step 5 — Model your decarbonisation levers

Scroll down to the three lever sliders. These let you model how 
different interventions reduce your 2030 liability.

**Lever 1 — Energy efficiency**

Your facility has ageing heat exchangers and suboptimal steam 
scheduling. An engineering audit suggests 12% reduction is achievable 
within 18 months without process redesign.

Set the slider to **12%**.

2030 liability reduction: **SGD 1.9M/year saved.**
The efficiency investment typically pays back within 2-3 years 
from energy bill savings alone — before counting the carbon tax saving.
This is the highest ROI lever. Always do this first.

**Lever 2 — ICC offsets**

Set to **5%** (maximum allowed under CPA).
Adjust the ICC price slider in the OPEX section above to model 
different market scenarios. The net saving card updates live.

**Lever 3 — Electrification + solar**

Your facility has three gas boilers used for low-temperature 
heating (below 200°C). These can be electrified and powered 
by rooftop solar. Estimated Scope 1 reduction: 6%.

Set to **6%**.

**Important:** This only reduces your carbon tax liability because 
you're replacing Scope 1 gas combustion — direct emissions from 
your own facility. Simply buying green electricity (Scope 2) 
does not reduce your carbon tax under Singapore's CPA, which 
taxes Scope 1 emissions only.

**Combined result:**

With efficiency at 12%, ICC offset at 5%, and electrification 
at 6%, the combined impact box shows:

2030 liability falls from **SGD 16.0M to ~SGD 9.5M**
— a **40% reduction** in carbon tax exposure.

Priority order for investment:
1. Energy efficiency — do immediately, highest ROI
2. ICC offsets — deploy now while arbitrage exists
3. Electrification — medium-term, requires capex planning

---

### Step 6 — Explore the full dataset

At the bottom of the tracker, the **Full dataset explorer** lets 
you compare any of the 70+ carbon pricing instruments in the 
World Bank dataset.

Suggested comparisons:

**Tax_CA** — Canada's carbon tax. One of the world's most 
aggressive trajectories. Useful benchmark for where Singapore 
might head post-2030.

**Tax_SE** — Sweden. The world's highest carbon tax at ~USD 130/t, 
introduced in 1991. Shows what a mature carbon price looks like.

**ETS_EU vs ETS_KR** — same mechanism (cap-and-trade), 
dramatically different prices. The contrast illustrates how 
cap stringency and free allocation design drive market outcomes.

**ETS_CN_Beijing vs ETS_CN** — China's national ETS vs one 
of its earlier regional pilots. Shows how carbon markets 
evolve from pilot to national scale.

---

## Key concepts reference

**Carbon tax:** Government sets the price. Facilities pay per tonne 
emitted. Predictable, legislated in advance.

**ETS (Emissions Trading System):** Government sets the cap 
(total emissions allowed). Market sets the price through trading 
of allowances.

**tCO₂e:** Tonnes of CO₂ equivalent. The standard unit. 
Converts all greenhouse gases into their CO₂ warming impact.

**Scope 1 emissions:** Direct emissions from your facility's 
own combustion and processes. What Singapore's carbon tax covers.

**Scope 2 emissions:** Indirect emissions from purchased 
electricity. Not covered by Singapore's carbon tax directly.

**ICC (International Carbon Credits):** Verified credits from 
projects that reduce or remove emissions internationally. 
Eligible for offsetting up to 5% of Singapore carbon tax liability.

**Additionality:** A credit is only real if the emission 
reduction wouldn't have happened without the carbon finance. 
The most important quality concept in carbon markets.

**Corresponding adjustment:** When a country sells a carbon 
credit internationally, it subtracts that reduction from its 
own national inventory — preventing double counting. 
Required for Singapore ICC eligibility under Article 6.2.

**CBAM (Carbon Border Adjustment Mechanism):** EU policy 
charging importers for the carbon content of goods from 
countries without equivalent carbon pricing. Live from 2026. 
Relevant for Singapore exporters to Europe.

---

## Data sources

- **Carbon prices:** World Bank Carbon Pricing Dashboard 
  (carbonpricingdashboard.worldbank.org) — April 2025 vintage
- **Singapore trajectory:** Carbon Pricing Act, NEA
- **ICC framework:** National Environment Agency Singapore
- **Article 6 guidance:** UNFCCC

---

*Built by Chaitanya Dongare*  
*Live app: https://chaitanya-dongare-asean-carbon-price-tracker-app-lspvx1.streamlit.app*  
*GitHub: https://github.com/Chaitanya-Dongare/asean-carbon-price-tracker*
