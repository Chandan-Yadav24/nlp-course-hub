from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import numpy as np

st.title("Neural Network Basics and Training")

st.markdown("""
Neural networks are computational models inspired by the structure and functioning of the human brain. They are composed of interconnected nodes organized into layers, with each layer performing specific computations on the input data. Neural networks are used in a wide range of applications, including image recognition, natural language processing, and reinforcement learning. Let's explore the basics of neural networks and their training process.
""")

st.header("1. Neural Network Basics")

image1_path = "assets/nn_structure.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Figure 1: Structure of neural network")

st.markdown("""
### Structure:
* **Input Layer:** The first layer of the neural network, which receives input data.
* **Hidden Layers:** Intermediate layers between the input and output layers. Each hidden layer consists of multiple neurons (nodes) that perform computations.
* **Output Layer:** The final layer of the neural network, which produces the output predictions.

### Neurons (Nodes):
Each neuron in a neural network performs two main computations:
1. **Weighted Sum:** It computes a weighted sum of the inputs, where each input is multiplied by its corresponding weight.
2. **Activation Function:** It applies an activation function to the weighted sum to introduce non-linearity and determine the output of the neuron.

### Connections (Edges):
* Neurons in adjacent layers are connected by weighted edges, representing the strength of the connections between neurons.
* During training, these weights are adjusted to minimize the difference between the predicted outputs and the true labels.

### Forward Propagation:
* Forward propagation is the process of passing input data through the neural network to produce predictions.
* The input data is multiplied by the weights and passed through the activation functions layer by layer until the output is obtained.
""")

st.header("2. Training Neural Networks")

image2_path = "assets/nn_training.png"
if os.path.exists(image2_path):
    st.image(image2_path, use_container_width=True, caption="Forward Propagation, Backpropagation, and Weight Updates")

st.markdown("""
### Loss Function:
* A loss function measures the difference between the predicted outputs and the true labels.
* The goal of training is to minimize this loss function, which represents the error of the neural network's predictions.

### Backpropagation:
* Backpropagation is the core algorithm used to train neural networks.
* It involves computing the gradients of the loss function with respect to the weights of the network using the chain rule of calculus.
* These gradients are used to update the weights in the direction that minimizes the loss function.

### Optimization Algorithms:
* Optimization algorithms, such as gradient descent and its variants (e.g., stochastic gradient descent, mini-batch gradient descent), are used to update the weights of the neural network during training.
* These algorithms adjust the weights in small steps to gradually converge towards the optimal values that minimize the loss function.

### Training Process:
1. **Initialization:** Initialize the weights of the neural network with small random values.
2. **Forward Propagation:** Pass the input data through the network to compute predictions.
3. **Loss Calculation:** Compute the loss function based on the predictions and true labels.
4. **Backpropagation:** Compute the gradients of the loss function with respect to the weights using backpropagation.
5. **Weight Update:** Use an optimization algorithm to update the weights of the network based on the computed gradients.
6. **Repeat:** Repeat steps 2-5 for multiple iterations (epochs) until the loss converges or a predefined stopping criterion is met.

> **Conclusion**: Neural networks are powerful machine learning models capable of learning complex patterns from data through their interconnected layers of neurons. Understanding the basics of neural networks, including their structure and training process, is essential for effectively applying them to various real-world tasks.
""")

st.divider()

st.header("💻 Interactive Practical: Neuron Activation Calculator")
st.markdown("Let's simulate a single neuron! Adjust the weights, bias, and select an activation function to see how the neuron computes its final output.")

with st.container(border=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        input1 = st.slider("Input 1 (x₁):", min_value=-5.0, max_value=5.0, value=1.0)
        weight1 = st.slider("Weight 1 (w₁):", min_value=-5.0, max_value=5.0, value=0.5)
    with col2:
        input2 = st.slider("Input 2 (x₂):", min_value=-5.0, max_value=5.0, value=-2.0)
        weight2 = st.slider("Weight 2 (w₂):", min_value=-5.0, max_value=5.0, value=-1.0)
    with col3:
        bias = st.slider("Bias (b):", min_value=-5.0, max_value=5.0, value=0.0)
        activation = st.selectbox("Activation Function:", ["Linear", "ReLU", "Sigmoid"])

    st.write("---")

    # Step 1: Weighted Sum
    weighted_sum = (input1 * weight1) + (input2 * weight2) + bias
    
    # Step 2: Activation
    if activation == "Linear":
        output = weighted_sum
    elif activation == "ReLU":
        output = max(0.0, weighted_sum)
    elif activation == "Sigmoid":
        output = 1 / (1 + np.exp(-weighted_sum))

    col4, col5 = st.columns(2)
    with col4:
        st.subheader("1. Weighted Sum (z)")
        st.latex("z = (x_1 \\cdot w_1) + (x_2 \\cdot w_2) + b")
        st.code(f"z = ({input1} * {weight1}) + ({input2} * {weight2}) + {bias} = {weighted_sum:.4f}")
        
    with col5:
        st.subheader("2. Final Output (a)")
        if activation == "Linear":
            st.latex("a = z")
        elif activation == "ReLU":
            st.latex("a = \\max(0, z)")
        elif activation == "Sigmoid":
            st.latex("a = \\frac{1}{1 + e^{-z}}")
        st.success(f"Output = {output:.4f}")
