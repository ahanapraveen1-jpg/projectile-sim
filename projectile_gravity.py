import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as sci

#constants
mass0 = 100000.0 #kg
max_thrust = 1500000.0 #N
Isp = 360.0 #s
tMECO = 220.0 #s main engine cutoff time

G = 6.6742 * 1e-11 #gravitational constant

#earth
radius_planet = 6371000.0 #m
mass_planet = 5.9722e24 #kg

#gravitational acceleration model
def gravity(x,y):
    global radius_planet, mass_planet

    #x out the equator, y up the north pole
    r = np.sqrt(x**2 + y**2)

    if r == 0:
        accelerationx = 0.0
        accelerationy = 0.0
    elif r < radius_planet:
        #linear scaling inside uniform sphere
        accelerationx = G * mass_planet * x/(radius_planet**3)
        accelerationy = G * mass_planet * y/(radius_planet**3)
    else:
        accelerationx = G * mass_planet * x/(r**3)
        accelerationy = G * mass_planet * y/(r**3)

    return np.array([accelerationx,accelerationy])

#add guidance
def propulsion(t):
    global max_thrust,Isp,tMECO

    if t < tMECO:
        thrust = max_thrust
    else:
        thrust = 0

    #angle of thrust
    theta = 10*np.pi/180.0
    thrustx = thrust * np.cos(theta)
    thrusty = thrust * np.sin(theta)

    ve = Isp * 9.81
    mdot = -thrust/ve #simplified rocket mass flow rate formula

    return np.array([thrustx,thrusty]),mdot

#y is altitude from center of planet along north pole
#x is the altitude from the center along the equator
def Eqns_motion(state,t):
    #state vector
    x = state[0]
    y = state[1]
    velx = state[2]
    vely = state[3]
    mass = state[4]

    ydot = vely
    xdot = velx

    #forces
    gravity_force = -gravity(x,y) * mass

    aerodynamics_force = np.array([0.0,0.0])

    thrust_force,mdot = propulsion(t)

    forces = gravity_force + aerodynamics_force + thrust_force

    #acceleration
    if mass > 0:
        ddot = forces/mass
    else:
        ddot = 0.0
        mdot = 0.0

    #compute time derivative of state vector
    statedot = np.array([xdot,ydot,ddot[0],ddot[1],mdot])

    return statedot

#print surface gravity
print("Surface gravity (m/s^2) = ",gravity(0,radius_planet))

#initial conditions for orbit
"""
x0 = radius_planet  + 600000
0 = 0.0
r0 = np.sqrt(x0**2 + y0**2)
velx0 = 0.0
vely0 = np.sqrt(G * mass_planet / r0)*1.1
period = 2*np.pi/np.sqrt(G * mass_planet) * r0**(3.0/2.0)*1.5 #Kepler's Third Law
"""

#initial conditions single stage rocket
x0 = radius_planet
y0 = 0.0
velx0 = 0.0
vely0 = 0.0
period = 500.0

stateinitial = np.array([x0,y0,velx0,vely0,mass0])

#time
tout = np.linspace(0,period,1000)

#numerical integration call
stateout = sci.odeint(Eqns_motion,stateinitial, tout)

#results
xout = stateout[:,0] #distance from center to projectile
yout = stateout[:,1]
altitude = np.sqrt(xout**2 + yout**2) - radius_planet
velxout = stateout[:,2]
velzout = stateout[:,3]
velout = np.sqrt(velxout**2 + velzout**2)
massout = stateout[:,4]

#plotting altitude
plt.plot(tout,altitude)
plt.xlabel("Time (s)")
plt.ylabel("Altitude (m)")
plt.text(
    1.00,0.00,
    f"Max altitude (m): {np.max(altitude):.4f}",
    transform=plt.gca().transAxes,
    ha="right",
    va="bottom",
    fontsize=10,
    color="black"
)
plt.grid()

#plotting velocity
plt.figure()
plt.plot(tout,velout)
plt.xlabel("Time (s)")
plt.ylabel("Total Speed (m/s)")
plt.grid()

#plotting mass
plt.figure()
plt.plot(tout,massout)
plt.xlabel("Time (s)")
plt.ylabel("Mass (kg)")
plt.grid()

#plotting 2D orbit
plt.figure()
plt.plot(xout,yout,'r-',label="Orbit")
plt.plot(xout[0],yout[0],'b*')
theta = np.linspace(0,2*np.pi,1000)
xplanet = radius_planet * np.sin(theta)
yplanet = radius_planet * np.cos(theta)
plt.plot(xplanet,yplanet,'g-',label="Planet")
plt.grid()
plt.legend()

plt.show()

