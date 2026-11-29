import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as sci

#constants
mass_projectile = 5 #mass = float(input("Enter mass of projectile (kg): "))
#flight_time = float(input("Enter time of projectile in air (s): "))

G = 6.6742 * 1e-11 #gravitational constant

#earth
radius_planet = 6371000.0 #m
mass_planet = 5.9722e24 #kg

#gravitational acceleration model
def gravity(y):
    r = abs(y)

    if r == 0:
        acceleration = 0.0
    elif r < radius_planet:
        #linear scaling inside uniform sphere
        acceleration = G * mass_planet * r/(radius_planet**3)
    else:
        acceleration = G * mass_planet/(r**2)

    return acceleration

# y is altitude of surface
def Eqns_motion(state,time):

    #state vector
    y = state[0]
    vely = state[1]

    ydot = vely

    #forces
    gravity_force = -gravity(y) * mass_projectile
    aerodynamics_force = 0.0
    thrust_force = 0.0
    forces = gravity_force + aerodynamics_force + thrust_force

    yddot = forces/mass_projectile #acceleration

    #compute time derivative of state vector
    statedot = np.array([ydot,yddot])

    return statedot

#print surface gravity
print("Surface gravity (m/s^2) = ",gravity(radius_planet))

#initial conditions
y0 = radius_planet #y0 = float(input("Enter the initial y-position of the projectile (m): "))
vely0 = 25*331.0 #mach 25
#vely0 = float(input("Enter the initial velocity of the projectile (m/s): "))
stateinitial = np.array([y0,vely0])

#time
timeout = np.linspace(0,300,1000)
stateout = sci.odeint(Eqns_motion,stateinitial,timeout)

#results
yout = stateout[:,0] #distance from center to projectile
altitude = yout - radius_planet
velzout = stateout[:,1]

#plotting
plt.plot(timeout,altitude,label="Altitude (m)")
plt.plot(timeout,velzout,label="Velocity (m/s)")
plt.xlabel("Time (s)")
plt.text(
    1.00,0.00,
    f"Max altitude (m): {np.max(altitude):.4f}",
    transform=plt.gca().transAxes,
    ha="right",
    va="bottom",
    fontsize=10,
    color="black"
)
plt.legend()
plt.grid(True)
plt.show()

