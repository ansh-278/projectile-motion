import math
#defining physical constants
g =9.81          #acceleration due to gravity 
v0 = float(input("Enter initial Velocity:"))
angle = float(input("Enter launch angle in degrees:"))
theta = math.radians(angle) #convert degrees into radian 


# breaking initial velocity vector into its respective components
vx = v0*math.cos(theta)
vy = v0*math.sin(theta)
print("\n --Projectile Informations--")
print(f"Initial Velocity : {v0:.2f} m/s")
print(f"Launch Angle : {angle:.2f}(degrees)")
print("acceletation due to gravity :" , g)
print("Extracting additional information from the given data")
print(f"Horizontal velocity : {vx: .2f} m/s")
print(f"Vertical velocity : {vy : .2f} m/s")


##numerical calculations 

#time settings
t = 0 
dt = 0.01   
x= 0.0
y =0.0
Hmax = 0.0
time_data =[]
x_data =[]
y_data =[]




# print("\n------Trajectory------")
# print("Times(s)     X(m)     Y(m)")
# while y>=0 :
#     print(f"{t: .2f}      {x: .2f}      {y: .2f}")

#     #position update
#     x = x + vx*dt
#     y = y+ vy*dt
#     if y > Hmax:
#         Hmax = y
    

#     #vertical velocity update
#     vy = vy - g*dt
#     #time update
#     t = t + dt





    # here in this code there is a problem because we are printing the position(in tabulation) before updating the values 
    #and after updating the values we are printing for the range and time taken so the values from the table doesnt match the value from range and time taken at the end
    #the second issue here is the loop stops when y become negative , which doesnt apply for real projectiles as they become zero. 








# print("\n------Trajectory------")
# print("Times(s)     X(m)     Y(m)")
# while y>=0 :
#     print(f"{t: .2f}      {x: .2f}      {y: .2f}")


#     if y > Hmax:
#         Hmax = y
#     if y < 0 :
#         y = 0        #considering : y is negative means it has already crossed the ground so we consider y = 0 and then calculate the time of flight for time taken
#         x =x 
#         break
#         #position update
#     x = x + vx*dt
#     y = y+ vy*dt
        

    

#     #vertical velocity update
#     vy = vy - g*dt
#     #time update
#     t = t + dt
 # slight errors , so we define a fraction which tells us by what fraction y reaches negative and how it influences the range and time of flight






print("\n-----Trajectory-----")
print("Time(s)     X(m)     Y(m)")
print(f"{t: .2f}   {x :.2f}   {y : .2f}")
while True :
    time_data.append(t)
    x_data.append(x)
    y_data.append(y)

    #stores previous information
    prev_t , prev_x , prev_y = t , x, y
    # position update
    x += vx*dt
    y += vy*dt -0.5*g*dt**2
    t += dt
    #update vertical velocity 
    vy = vy -g*dt
    if y >Hmax :
        Hmax = y
    if y < 0:
        # interpolate to find the point where y = 0
        frac = prev_y/(prev_y-y) #fraction of dt between previous step and this step
        t = prev_t +frac*dt
        x = prev_x + frac*(x-prev_x)
        y = 0.0
        # store landing points
        time_data.append(t)
        x_data.append(x)
        y_data.append(y)
        print(f"{t: .2f}   {x :.2f}   {y : .2f}")
        break
    print(f"{t: .2f}   {x :.2f}   {y : .2f}")

print(f"Maximum Height : {Hmax: .2f} m")
print(f"Total Range Of Projectile :{x : .2f} m")
print(f"Total time of projectile : {t : .2f} s")



# so ihave run it and ir works perfectly with 0% error ( no error found till now !!!)

import matplotlib.pyplot as plt
# find max height and its position
max_height_index = y_data.index(max(y_data))
max_x = x_data[max_height_index]
max_y = y_data[max_height_index]

#trajectory 

plt.plot(x_data , y_data ,label="Trajectory")
plt.scatter(0,0,label="Launch")                                                       #mark launch point 
plt.scatter(max_x, max_y, label="Maximum Height")
plt.annotate(f"Max Height\n{max_x: .2f}, {max_y: .2f}"  , (max_x, max_y))             #mark max height reached 
plt.scatter(x_data[-1] ,y_data[-1], label="Landing")                                  # mark landing point 
plt.xlabel("Horizontal Distance (m)")
plt.ylabel("Height (m)")
plt.title("Projectile Trajectory")
plt.grid(True)
plt.legend()
#analyse trajectory 
ana_x = x_data
ana_y =[x*math.tan(theta)- (g*x**2)/(2*v0**2 *math.cos(theta)**2) for x in ana_x]
plt.plot(ana_x , ana_y , linestyle="--" ,label ="Analytical Trajectory")
plt.legend()
plt.show()