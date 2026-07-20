# Leaky Integrate-and-Fire Neuron Model

A numerical simulation project of the Leaky Integrate-and-Fire (LIF) neuron model.

## Introduction

This project implements a basic LIF neuron using Python and the explicit Euler method.

## Membrane potential dynamics

The membrane potential follows:

$$
\frac{dV}{dt}=\frac{E_l-V+RI}{\tau}
$$

When the membrane potential reaches the threshold ($V_t$), a spike is generated and the voltage resets.
## Model Parameters

|Parameter|Value|
|-|-|
|dt|0.1 ms|
|T|1000 ms|
|El|-70 mV|
|Vr|-70 mV|
|Vt|-50 mV|
|tau|20 ms|
|R|10|


## Experiments

### 1. F-I Curve

Study the relationship between input current and firing rate.

![FI curve](figures/ficurve.png)


### 2. Effect of membrane time constant

Study how tau changes neuronal response.

![tau](figures/taus.png)


### 3. Voltage response

Compare voltage dynamics under different tau.

![Voltage](figures/V_tau.png)


### 4. Threshold effect

Study how threshold voltage affects firing rate.

![Vt](figures/Vt.png)


### 5. Noise effect

Study stochastic input effects.

![Noise](figures/noise.png)



## How to run

Install requirements:

```bash
pip install -r requirements.txt
```

Run:

```bash
python code/LIFexperiment.py
```


## Report

The full report is available:

`report/LIF_project_report.pdf`


## Future work

- Add refractory period
- Stochastic LIF model
- Adaptive Exponential Integrate-and-Fire model
- Spiking neural networks
