import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as sci

#constants
mass_projectile = 5 #mass = float(input("Enter mass of projectile (kg): "))

G = 6.6742 * 1e-11 #gravitational constant

#earth
radius_planet = 6371000.0 #m
mass_planet = 5.9722e24 #kg

#gravitational acceleration model
def gravity(x,y):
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

#y is altitude from center of planet along north pole
#x is the altitude from the center along the equator
def Eqns_motion(state,time):

    #state vector
    x = state[0]
    y = state[1]
    velx = state[2]
    vely = state[3]

    ydot = vely
    xdot = velx

    #forces
    gravity_force = -gravity(x,y) * mass_projectile
    aerodynamics_force = np.array([0.0,0.0])
    thrust_force = np.array([0.0,0.0])
    forces = gravity_force + aerodynamics_force + thrust_force

    ddot = forces/mass_projectile #acceleration

    #compute time derivative of state vector
    statedot = np.array([xdot,ydot,ddot[0],ddot[1]])

    return statedot

#print surface gravity
print("Surface gravity (m/s^2) = ",gravity(0,radius_planet))

#initial conditions
x0 = radius_planet  + 600000 #y0 = float(input("Enter the initial y-position of the projectile (m): "))
y0 = 0.0
r0 = np.sqrt(x0**2 + y0**2)
velx0 = 0.0
vely0 = np.sqrt(G * mass_planet / r0)*1.1
stateinitial = np.array([x0,y0,velx0,vely0])

#time
period = 2*np.pi/np.sqrt(G * mass_planet) * r0**(3.0/2.0)*1.5 #Kepler's Third Law
timeout = np.linspace(0,period,1000)

#numerical integration call
stateout = sci.odeint(Eqns_motion,stateinitial,timeout)

#results
xout = stateout[:,0] #distance from center to projectile
yout = stateout[:,1]
altitude = np.sqrt(xout**2 + yout**2) - radius_planet
velxout = stateout[:,2]
velzout = stateout[:,3]
velout = np.sqrt(velxout**2 + velzout**2)

#plotting altitude
plt.plot(timeout,altitude)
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
plt.plot(timeout,velout)
plt.xlabel("Time (s)")
plt.ylabel("Total Speed (m/s)")
plt.grid()

#plotting 2D orbit
plt.figure()
plt.plot(xout,yout,'r-',label="Orbit")
plt.plot(xout[0],yout[0],'b*')
theta = np.linspace(0,2*np.pi,100)
xplanet = radius_planet * np.sin(theta)
yplanet = radius_planet * np.cos(theta)
plt.plot(xplanet,yplanet,'g-',label="Planet")
plt.grid()
plt.legend()

plt.show()

