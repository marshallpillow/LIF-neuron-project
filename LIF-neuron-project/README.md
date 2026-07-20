# Leaky Integrate-and-Fire Neuron Model

A numerical simulation project of the Leaky Integrate-and-Fire (LIF) neuron model.

## Introduction

The Leaky Integrate-and-Fire (LIF) model is one of the simplest mathematical models for neuronal dynamics.

This project investigates how input current, membrane time constant, firing threshold and noise influence neuronal firing behavior.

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
|R|10 GΩ|


## Experiments

### 1. F-I Curve

The F-I curve shows that firing rate increases approximately linearly after the input current exceeds the firing threshold.

![FI curve](figures/ficurve.png)


### 2. Effect of membrane time constant

Increasing the membrane time constant slows down voltage dynamics and decreases the firing rate.

![tau](figures/taus.png)


### 3. Voltage response

Higher threshold voltage reduces neuronal excitability and decreases firing frequency.

![Voltage](figures/V_tau.png)


### 4. Threshold effect

Study how threshold voltage affects firing rate.

![Vt](figures/Vt.png)


### 5. Noise effect

Study the influence of noisy input current on firing behavior.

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
