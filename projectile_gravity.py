import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as sci

"""constants"""
mass = float(input("Enter mass of projectile (kg): "))
flight_time = float(input("Enter time of projectile in air (s): "))

# y is altitude of surface
def Eqns_motion(state,time):

    #state vector
    y = state[0]
    vely = state[1]

    ydot = vely

    #forces
    gravity = -9.8 * mass
    aerodynamics = 0.0
    thrust = 0.0
    forces = gravity + aerodynamics + thrust

    yddot = forces/mass #acceleration

    #compute dot product of state vector
    statedot = np.array([ydot,yddot])

    return statedot

#initial conditions
y0 = float(input("Enter the initial y-position of the projectile (m): "))
vely0 = float(input("Enter the initial velocity of the projectile (m/s): "))
stateinitial = np.array([y0,vely0])

#time
timeout = np.linspace(0,flight_time,1000)
stateout = sci.odeint(Eqns_motion,stateinitial,timeout)

#results
altitude = stateout[:,0]
velocity = stateout[:,1]
print("Max altitude (m):",np.max(altitude))

#plotting
plt.plot(timeout,altitude,label="Altitude (m)")
plt.plot(timeout,velocity,label="Velocity (m/s)")
plt.axhline(0,color="black",linestyle="--",linewidth=1)
plt.xlabel("Time (s)")
plt.legend()
plt.grid(True)
plt.show()

