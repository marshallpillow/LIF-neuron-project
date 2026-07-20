import numpy as np
import matplotlib.pyplot as plt


# ======================
# basic parameters
# ======================

dt = 0.1
T = 1000

tau = 20

Vr = -70
Vt = -50
El = -70

R = 10



# ======================
# LIF model
# ======================

def LIF(I):

    V = np.zeros(int(T/dt))

    V[0] = El

    spikes=[]


    for t in range(1,len(V)):


        # Euler method
        dV = (El-V[t-1]+R*I)/tau


        V[t] = V[t-1] + dV*dt



        # spike condition
        if V[t] > Vt:

            spikes.append(t*dt)

            V[t]=Vr



    # firing rate
    firing_rate=len(spikes)/(T/1000)


    return firing_rate, spikes, V



# =================================================
# Experiment 1:
# F-I curve
# =================================================


currents=np.arange(0,5,0.1)

rates=[]


for I in currents:


    rate,spikes,V=LIF(I)

    rates.append(rate)



plt.figure()

plt.plot(currents,rates)

plt.xlabel("Input current I")

plt.ylabel("Firing rate (Hz)")

plt.title("F-I curve")

plt.show()



# =================================================
# Experiment 2:
# Effect of tau
# =================================================


taus=[5,10,20,40,80]


rates_tau=[]


# fixed input current

I=2.5



for tau in taus:


    rate,spikes,V=LIF(I)


    print("tau =",tau,
          " firing rate =",rate)


    rates_tau.append(rate)



plt.figure()


plt.plot(taus,rates_tau,'o-')


plt.xlabel("tau (ms)")

plt.ylabel("Firing rate (Hz)")


plt.title("Effect of tau")


plt.show()



# =================================================
# Experiment 3:
# Compare membrane potential for different tau
# =================================================


taus=[5,20,80]


plt.figure()


for tau in taus:


    rate,spikes,V=LIF(I)


    plt.plot(V,label="tau="+str(tau))



plt.xlabel("time step")

plt.ylabel("Voltage (mV)")


plt.title("Voltage response with different tau")


plt.legend()

plt.show()

# =================================================
# Experiment 4:
# Effect of Vt (threshold)
# =================================================


thresholds=[-60,-55,-50,-45,-40]


rates_Vt=[]


# 固定输入电流

I=2.5


# 固定tau

tau=20



for Vt in thresholds:


    rate,spikes,V=LIF(I)


    print("Vt =",Vt,
          " firing rate =",rate)


    rates_Vt.append(rate)



plt.figure()


plt.plot(thresholds,rates_Vt,'o-')


plt.xlabel("Vt (mV)")

plt.ylabel("Firing rate (Hz)")


plt.title("Effect of Vt on firing rate")


plt.show()

# =================================================
# Experiment 5:
# Effect of noise current
# =================================================


noise_levels=[0,0.2,0.5,1,2]


rates_noise=[]


I=2.5


for noise in noise_levels:


    rates=[]


    for i in range(50):


    
        I_noise = I + noise*np.random.randn()


        rate,spikes,V=LIF(I_noise)


        rates.append(rate)




    mean_rate=np.mean(rates)


    print("noise =",noise,
          " firing rate =",mean_rate)


    rates_noise.append(mean_rate)



plt.figure()


plt.plot(noise_levels,rates_noise,'o-')


plt.xlabel("Noise intensity")

plt.ylabel("Firing rate (Hz)")


plt.title("Effect of noise on firing rate")


plt.show()