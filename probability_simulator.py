import streamlit as st
import random
import matplotlib.pyplot as plt

st.title("🎲 Probability Simulator")

# Select experiment
experiment = st.selectbox("Choose Experiment", ["Coin Toss", "Dice Roll"])

# Number of trials
trials = st.slider("Number of Trials", 10, 1000, 100)

results = []

# Simulation
if st.button("Run Simulation"):

    if experiment == "Coin Toss":
        for _ in range(trials):
            results.append(random.choice(["Heads", "Tails"]))

    elif experiment == "Dice Roll":
        for _ in range(trials):
            results.append(random.randint(1, 6))

    # Count frequency
    from collections import Counter
    count = Counter(results)

    st.write("### Frequency")
    st.write(count)

    # Probability
    st.write("### Experimental Probability")
    for key, value in count.items():
        st.write(f"{key}: {value/trials:.2f}")

    # Graph
    st.write("### Graph")
    fig, ax = plt.subplots()
    ax.bar(count.keys(), count.values())
    st.pyplot(fig)