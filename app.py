import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

st.title("Simple Linear Regression App")

st.markdown("""
This app demonstrates simple linear regression.
You can adjust the parameters of the data generation in the sidebar.
""")

# Sidebar for user inputs
st.sidebar.header("Data Generation Parameters")
a = st.sidebar.slider("Slope (a)", -10.0, 10.0, 2.5, 0.1)
noise = st.sidebar.slider("Noise", 0.0, 10.0, 1.0, 0.1)
num_points = st.sidebar.slider("Number of Points", 50, 500, 100, 10)
b = 5 # Intercept

# Data Generation
st.markdown("## 1. Data Understanding and Preparation")
st.markdown(f"We generate data using the formula: `y = {a:.1f} * x + {b} + noise`")

def generate_data(a, noise, num_points):
    X = np.linspace(-10, 10, num_points)
    y = a * X + b + np.random.randn(num_points) * noise
    return pd.DataFrame({'x': X, 'y': y})

data = generate_data(a, noise, num_points)

st.markdown("### Generated Data")
st.write(data.head())

# Modeling
st.markdown("## 2. Modeling")
st.markdown("We use scikit-learn's `LinearRegression` model to fit the data.")

model = LinearRegression()
model.fit(data[['x']], data['y'])

learned_a = model.coef_[0]
learned_b = model.intercept_

st.markdown(f"The model learned the following parameters:")
st.metric(label="Learned Slope (a)", value=f"{learned_a:.2f}", delta=f"{learned_a - a:.2f}")
st.metric(label="Learned Intercept (b)", value=f"{learned_b:.2f}", delta=f"{learned_b - b:.2f}")


# Evaluation
st.markdown("## 3. Evaluation")
st.markdown("We visualize the results by plotting the original data, the true line, and the fitted line.")

fig, ax = plt.subplots()
ax.scatter(data['x'], data['y'], label="Generated Data")
ax.plot(data['x'], a * data['x'] + b, color='g', linestyle='--', label="True Line")
ax.plot(data['x'], model.predict(data[['x']]), color='r', label="Fitted Line")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend()

st.pyplot(fig)

r_squared = model.score(data[['x']], data['y'])
st.markdown("### R-squared")
st.write(f"The R-squared value is {r_squared:.2f}, which indicates how well the model fits the data.")