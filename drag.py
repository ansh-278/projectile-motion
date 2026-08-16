import numpy as np

# set initial conditions
dt, k, g = 0.1, 0.47 ,9.81
x , y , t ,Hmax = 0.0,0.0,0.0,0.0
area= 0.00785
mass= 0.5
data_t =[]
data_x=[]
data_y=[]


 # take datas from the user 
v0 = float(input("Enter initial velocity:"))
angle = float(input("Enter Launch Angle in degrees:"))
rho = float(input("Enter the density of the medium:"))
print("Default values taken:\n mass: 0.50 Kgs \narea: 0.00785 sq m  \ndrag coeffiecient(k): 0.47")

#convert degrees to radian
theta = np.radians(angle)
#break the velocity into its respective components
vx = v0*np.cos(theta)
vy = v0*np.sin(theta)

 
''' the magnitude of drag in a medium is known to be : F =k*0.5 *(rho*v^2)(A) 
where k is the proportionality constant 
rho is the density factor of medium
v is the velocity of the object 
A is the area of the object exposed to the medium '''




# printing trajectory 
print("\n ----Trajectory Points----")
print("Time(s)      X(m)      Y(m)")
print(f"{t : .2f}      {x : .2f}      {y: .2f}")
while True :
    # formulating v_net as for half of the range range the v_net changes as vx and vy keeps changing
    v= np.sqrt(vx**2 + vy**2)
    #acceleration in x and y direction
    ax = - (0.5 *area*rho *k*v*vx)/mass
    ay = -(g +(0.5 *area*rho *k*v*vy)/mass)

    #stores data in list
    data_t.append(t)
    data_x.append(x)
    data_y.append(y)
    #stores previous data
    prev_t , prev_x , prev_y = t , x, y
    vx= vx + ax*dt
    vy= vy + ay*dt
    x += vx*dt
    y+= vy*dt
    t += dt
    if y > Hmax:
        Hmax =y
    if y < 0:
        frac= prev_y/(prev_y-y)
        t = prev_t+ frac*dt
        x = prev_x + frac*(x-prev_x)
        y= 0.0
        data_t.append(t)
        data_x.append(x)
        data_y.append(y)
        print(f"{t: .2f}      {x: .2f}      {y : .2f}")
        break
    print(f"{t: .2f}      {x: .2f}      {y : .2f}")
print(f'''Maximum height:{Hmax : .2f} \nRange:{x : .2f} \nTime of flight:{t: .2f}''')



#graph
import matplotlib.pyplot as plt
plt.plot(data_x, data_y ,label="Trajectory under drag force")
plt.scatter(0,0, label="Launch points")
i = data_y.index(Hmax)
xmax= data_x[i]
ymax= data_y[i]
plt.scatter(xmax, ymax, label="Maximum Height")
plt.annotate(f"max height \n{xmax: .2f}, \n{ymax: .2f} ", (xmax,ymax))
plt.xlabel("Horizontal Range")
plt.ylabel("Vertical Height")
plt.title("Projectile Under Drag Force")
plt.grid(True)
plt.show()