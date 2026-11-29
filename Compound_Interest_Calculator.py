import streamlit as st
import pandas as pd
import plotly.express as px
import math

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Compound Interest Calculator",
    page_icon="💰",
    layout="wide"
)

# ---------------------------------
# DEFAULT VALUES AND RESET
# ---------------------------------

def reset_values():
    st.session_state["principal"] = 10000.0
    st.session_state["rate"] = 10.0
    st.session_state["time"] = 2.0
    st.session_state["frequency"] = "Yearly"
    st.session_state["result"] = None


if "principal" not in st.session_state:
    st.session_state["principal"] = 10000.0

if "rate" not in st.session_state:
    st.session_state["rate"] = 10.0

if "time" not in st.session_state:
    st.session_state["time"] = 2.0

if "frequency" not in st.session_state:
    st.session_state["frequency"] = "Yearly"

if "result" not in st.session_state:
    st.session_state["result"] = None


# ---------------------------------
# CALCULATION FUNCTION
# ---------------------------------

def calculate_compound_interest(principal, rate, time, n):

    amount = principal * (
        1 + rate / (100 * n)
    ) ** (n * time)

    compound_interest = amount - principal

    return amount, compound_interest


# ---------------------------------
# PAGE TITLE
# ---------------------------------

st.title("💰 Compound Interest Calculator")

st.write(
    "A simple and interactive application "
    "to calculate compound interest and investment growth."
)

st.divider()

# ---------------------------------
# SIDEBAR
# ---------------------------------



st.sidebar.write("**Project:** Compound Interest Calculator")

st.sidebar.divider()


# ---------------------------------
# INPUT SECTION
# ---------------------------------

st.header("📝 Investment parameters")

col1, col2 = st.columns(2)

with col1:

    principal = st.number_input(
        "Principal Amount (₹)",
        min_value=0.0,
        value=st.session_state["principal"],
        step=1000.0,
        key="principal"
    )

    rate = st.number_input(
        "Annual Interest Rate (%)",
        min_value=0.0,
        value=st.session_state["rate"],
        step=0.5,
        key="rate"
    )

with col2:

    time = st.number_input(
        "Time Period (Years)",
        min_value=0.0,
        value=st.session_state["time"],
        step=1.0,
        key="time"
    )

    frequency = st.selectbox(
        "Compounding Frequency",
        ["Yearly", "Half-Yearly", "Quarterly", "Monthly"],
        key="frequency"
    )

frequency_values = {
    "Yearly": 1,
    "Half-Yearly": 2,
    "Quarterly": 4,
    "Monthly": 12
}

n = frequency_values[frequency]

st.divider()

# ---------------------------------
# BUTTONS
# ---------------------------------

button1, button2 = st.columns(2)

with button1:
    calculate_button = st.button(
        "🧮 Calculate Interest",
        use_container_width=True
    )

with button2:
    st.button(
        "🔄 Reset",
        on_click=reset_values,
        use_container_width=True
    )

# ---------------------------------
# PERFORM CALCULATION
# ---------------------------------

if calculate_button:

    if principal <= 0:
        st.session_state["result"] = None
        st.error("Please enter a principal amount greater than zero.")

    elif time <= 0:
        st.session_state["result"] = None
        st.error("Please enter a time period greater than zero.")

    else:

        amount, interest = calculate_compound_interest(
            principal, rate, time, n
        )

        simple_interest = (principal * rate * time) / 100

        st.session_state["result"] = {
            "principal": principal,
            "rate": rate,
            "time": time,
            "frequency": frequency,
            "n": n,
            "amount": amount,
            "interest": interest,
            "simple_interest": simple_interest
        }


# ---------------------------------
# DISPLAY RESULTS
# ---------------------------------

result = st.session_state["result"]

if result is not None:

    st.divider()

    st.header("📊 Calculation Results")

    principal = result["principal"]
    rate = result["rate"]
    time = result["time"]
    n = result["n"]
    amount = result["amount"]
    interest = result["interest"]
    simple_interest = result["simple_interest"]

    # Result cards

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Principal Amount",
        f"₹{principal:,.2f}"
    )

    col2.metric(
        "Compound Interest",
        f"₹{interest:,.2f}"
    )

    col3.metric(
        "Total Amount",
        f"₹{amount:,.2f}"
    )

    st.success("Your compound interest calculation is complete!")

   

    # ---------------------------------
    # INVESTMENT GROWTH TABLE
    # ---------------------------------

    st.subheader("📅 Yearly Growth Analysis")

    periods = [0.0]

    whole_years = math.floor(time)

    for year in range(1, whole_years + 1):
        if year < time:
            periods.append(float(year))

    if time > 0:
        periods.append(float(time))

    growth_data = []

    for period in periods:

        value = principal * (
            1 + rate / (100 * n)
        ) ** (n * period)

        growth_data.append({
            "Time (Years)": period,
            "Investment Value (₹)": round(value, 2),
            "Interest Earned (₹)": round(value - principal, 2)
        })

    growth_df = pd.DataFrame(growth_data)

    st.dataframe(
        growth_df,
        use_container_width=True,
        hide_index=True
    )

    # ---------------------------------
    # INTERACTIVE GROWTH CHART
    # ---------------------------------

    st.subheader("📉 Compound Growth Curve")

    fig = px.line(
        growth_df,
        x="Time (Years)",
        y="Investment Value (₹)",
        markers=True,
        title="Wealth Accumulation Over Time"
    )

    fig.update_layout(
        xaxis_title="Time (Years)",
        yaxis_title="Amount (₹)",
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ---------------------------------
    # FREQUENCY COMPARISON
    # ---------------------------------

    st.subheader("🔍 Compounding Frequency Comparison")

    frequency_data = []

    for name, periods_per_year in frequency_values.items():

        freq_amount, freq_interest = calculate_compound_interest(
            principal,
            rate,
            time,
            periods_per_year
        )

        frequency_data.append({
            "Frequency": name,
            "Total Amount (₹)": round(freq_amount, 2),
            "Compound Interest (₹)": round(freq_interest, 2)
        })

    frequency_df = pd.DataFrame(frequency_data)

    st.dataframe(
        frequency_df,
        use_container_width=True,
        hide_index=True
    )

    # ---------------------------------
    # DOWNLOAD REPORT
    # ---------------------------------

    st.subheader("📥 Download Your Report")

    csv_data = growth_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Growth Report (CSV)",
        data=csv_data,
        file_name="Compound_Interest_Report.csv",
        mime="text/csv"
    )

    # ---------------------------------
    # FORMULA DISPLAY
    # ---------------------------------

    with st.expander("📖 View Calculation Formula"):

        st.latex(
            r"A=P\left(1+\frac{R}{100n}\right)^{nt}"
        )

        st.latex(r"CI=A-P")

        st.write("Where:")

        st.write("P = Principal Amount")
        st.write("R = Annual Interest Rate")
        st.write("n = Compounding Frequency per Year")
        st.write("t = Time Period in Years")
        st.write("A = Final Amount")
        st.write("CI = Compound Interest")

# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "Disclaimer: This calculator provides mathematical estimates "
    "and does not represent actual bank interest rates or guaranteed returns."
)