from tkinter import *
from tkinter import messagebox
import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation

root = Tk()
root.configure(background='#686A70')

pendiente = StringVar()
cordxy1 = StringVar()
cordxy2 = StringVar()
angulo = StringVar()
gravedad = 9.81
velocidad_inicial = StringVar()

an = 0
vi = 0
x1 = 0
y1 = 0
x2 = 0
y2 = 0
m = 0
xpos = 0
ypos = 0
xvalue = range(-10, 10)

#-----------------------------SCREEN CENTERED-------------------------------
w = 500
h = 500

ws = root.winfo_screenwidth()
hs = root.winfo_screenheight()
x = (ws/2) - (w/2)
y = (hs/2) - (h/2)

root.geometry('%dx%d+%d+%d' % (w, h, x, y))
root.resizable(False, False)

root.title("Projectile Motion")

#-----------------------------CREACION DE MENUS----------------------------------
menu = Menu(root)
root.config(menu = menu)

#-----------------------------SUB MENU MOTION SIM----------------------------------
def get_intervals(vinitial, angle):

    t_flight = 2*vinitial*math.sin(angle)/gravedad
    intervals = []
    start = 0
    interval = 0.005
    while start < t_flight:
        intervals.append(start)
        start = start + interval
    return intervals

def update_position(i, circle, intervals, vinitial, angle):

    t = intervals[i]
    x = vinitial*math.cos(angle)*t
    y = vinitial*math.sin(angle)*t - 0.5*gravedad*t*t
    circle.center = x, y
    return circle,

def create_animation(vinitial, angle):

    plt.style.use('ggplot')
    intervals = get_intervals(vinitial,angle)

    xmin = 0
    xmax = vinitial*math.cos(angle)*intervals[-1]
    ymin = 0
    t_max = vinitial*math.sin(angle)/gravedad
    ymax = vinitial*math.sin(angle)*t_max - 0.5*gravedad*t_max**2

    plotmax = max(xmax, ymax)
    fig = plt.gcf()

    ax = plt.axes(xlim=(xmin, plotmax), ylim=(ymin, plotmax))

    ax.set_aspect('equal')


    rad = plotmax/20.

    circle = plt.Circle((xmin, ymin), rad)
    ax.add_patch(circle)
    anim = animation.FuncAnimation(fig, update_position,
                        fargs=(circle, intervals, vinitial, angle),
                        frames=len(intervals), interval=1,
                        repeat=False)

    plt.title('PROJECTILE MOTION SIMULATOR')
    plt.xlabel('X AXIS')
    plt.ylabel('Y AXIS')
    plt.plot(xvalue, [f(i) for i in xvalue])
    plt.plot(xpos,ypos,'ro')
    plt.show()

def motionSim():
    global an, vi, vinitial, angle


    try:
        vinitial = vi
        angle = an
    except ValueError:
        print('You Entered an invalid input')
    else:
        angle = (math.radians(angle))
        create_animation(vinitial, angle)

optmenu = Menu(menu, tearoff = 0)
optmenu.add_command(label = "Motion Simulator", command = motionSim)
optmenu.add_separator()

#-----------------------------SUB MENU CHART----------------------------------

def f(xvalue):
    global m,x2,y2
    return m*xvalue+((m*-x2)+y2)

def chart():

    global an,vi,gravedad,x1,x2,y1,y2,xpos,ypos,xvalue

#----------------DOTS,INTERCEPT PLOT-------------------
    print(x1,y1,x2,y2)
    plt.style.use('ggplot')
    plt.axis([0, 85, 0, 85])
    plt.plot(x1,y1,'ro')
    plt.plot(x2,y2,'ro')

    plt.plot(xvalue, [f(i) for i in xvalue])

    plt.plot(xpos,ypos,'ro')
    plt.annotate('INTERCEPT', xy=(xpos,ypos), xycoords='data', textcoords='offset points', arrowprops=dict(arrowstyle="->"))

    p1 = [x1,x2]
    p2 = [y1,y2]
    plt.legend(['Slope Value:',str(m)])
    plt.plot(p1, p2)
# ----------------DOTS,INTERCEPT PLOT-------------------

    theta = an*math.pi/180

    x = np.array(range(85))
    y = (x*math.tan(theta))-((gravedad*math.sin(math.pi/36))/((2*vi*vi)*math.cos(theta)*math.cos(theta)))*x*x
    plt.plot(x,y)
    plt.show()


optmenu.add_command(label = "Parable Chart", command = chart)
optmenu.add_separator()

#-----------------------------SUB MENU RESET----------------------------------

def reset_fields():

    anguloEntry.delete(0,END)
    velocidadEntry.delete(0,END)
    cordxy1Entry.delete(0,END)
    cordxy2Entry.delete(0,END)
    resultText.delete(1.0,END)

optmenu.add_command(label = "Reset Fields", command = reset_fields)
optmenu.add_separator()

#-----------------------------SUB MENU SALIR----------------------------------
def salirAplicacion():

    valor = messagebox.askokcancel("Exit", "This will End PJ MOTION session")

    if(valor == True):

        root.destroy()

optmenu.add_command(label = "Exit", command = salirAplicacion)
menu.add_cascade(label = "Chart Generator", menu = optmenu)


#-----------------------------USER INTERFACE----------------------------------



#-----------------------------LABELS----------------------------------
frame2 = Frame(root)
frame2.config(background = '#686A70')
frame2.pack()

titleLabel = Label(frame2, background="#686A70", foreground = '#273746', text = 'Projectile Motion & Landing Calculator:')
titleLabel.config(font=('Impact', 20))
titleLabel.grid(row = 0, column = 0, padx = 5, pady = 5)

frame = Frame(root, width = 500, height = 500)
frame.config(background = '#686A70')
frame.pack()

anguloLabel = Label(frame, background="#686A70", foreground = 'white', text = 'ANGLE:')
anguloLabel.config(font=('Impact', 20))
anguloLabel.grid(row = 1, column = 0, padx = 5, pady = 5)

velocidadLabel = Label(frame, background="#686A70", foreground = 'white', text = 'VELOCITY:')
velocidadLabel.config(font=('Impact', 20))
velocidadLabel.grid(row = 2, column = 0, padx = 5, pady = 5)

cordxy1Label = Label(frame, background="#686A70", foreground = 'white', text = 'COORDINATE 1:')
cordxy1Label.config(font=('Impact', 20))
cordxy1Label.grid(row = 3, column = 0, sticky = 'w', padx = 5, pady = 5)

cordxy2Label = Label(frame, background="#686A70", foreground = 'white', text = 'COORDINATE 2:')
cordxy2Label.config(font=('Impact', 20))
cordxy2Label.grid(row = 4, column = 0, sticky = 'w', padx = 5, pady = 5)


#-----------------------------ENTRYS----------------------------------

anguloEntry = Entry(frame, textvariable = angulo)
anguloEntry.config(background = "#D4D6DB")
anguloEntry.grid(row = 1, column = 1, padx = 5, pady = 5)

velocidadEntry = Entry(frame, textvariable = velocidad_inicial)
velocidadEntry.config(background = "#D4D6DB")
velocidadEntry.grid(row = 2, column = 1, padx = 5, pady = 5)

cordxy1Entry = Entry(frame, textvariable = cordxy1)
cordxy1Entry.config(background = "#D4D6DB")
cordxy1Entry.grid(row = 3, column = 1, padx = 5, pady = 5)

cordxy2Entry = Entry(frame, textvariable = cordxy2)
cordxy2Entry.config(background = "#D4D6DB")
cordxy2Entry.grid(row = 4, column = 1, padx = 5, pady = 5)



#-----------------------------BUTTONS----------------------------------
frame3 = Frame(root)
frame3.config(background = '#686A70')
frame3.pack()
def on_enter(e):
    calculateButton['background'] = '#44698E'

def on_leave(e):
    calculateButton['background'] = '#273746'


def calculo():
    global an,vi,x1,x2,y1,y2,m,xpos,ypos

    resultText.delete(1.0,END)


    punto1 = str(cordxy1.get())
    punto2 = str(cordxy2.get())
    angle = int(angulo.get())
    velocity = float(velocidad_inicial.get())

    p1 = punto1.split(',')
    p2 = punto2.split(',')

    an = angle
    vi = velocity
    x1 = int(p1[0])
    y1 = int(p1[1])
    x2 = int(p2[0])
    y2 = int(p2[1])

    print(an)
    print(vi)

    m = (y2-y1)/(x2-x1)
    print("Pendiente:",m)
    print("Punto 1: ",x1,y1)
    print("Punto 2: ",x2,y2)


#____________________________________________________________________________
    if(m > 0):
        print("IF USADO: 1")

        xpos = (-(((pow(vi, 2) * math.cos(float(an*math.pi/180)) * math.cos(float(an*math.pi/180))) * (-math.tan(float(an*math.pi/180)) + (m) - (math.sqrt((pow(
            vi, 2) * math.cos(float(an*math.pi/180)) * math.cos(float(an*math.pi/180)) * (pow(math.tan(float(an*math.pi/180)) - (m), 2)) + (2 * (gravedad*math.sin(math.pi/36)) * (
                    ((m) * x2) - y2))) / (pow(vi, 2) * math.cos(float(an*math.pi/180)) * math.cos(float(an*math.pi/180))))))) / (gravedad*math.sin(math.pi/36))))

        ypos = (m)*(xpos) - ((m)*(x2)) + (y2)

        resultText.insert(END, "LANDING RESULTS:")
        resultText.insert(END, "\nAngle: " + str(an))
        resultText.insert(END, "\nVelicity: " + str(vi))
        resultText.insert(END, "\nSlope: " + str(round(m,2)))
        resultText.insert(END, "\nPX: " + str(round(xpos,2)))
        resultText.insert(END, "\nPY: " + str(round(ypos,2)))

    if(m < 0):
        print("IF USADO: 2")

        xpos = (-(((pow(vi, 2) * math.cos(float(an*math.pi/180)) * math.cos(float(an*math.pi/180))) * (-math.tan(float(an*math.pi/180)) + (m) + (math.sqrt((pow(
            vi, 2) * math.cos(float(an*math.pi/180)) * math.cos(float(an*math.pi/180)) * (pow(math.tan(float(an*math.pi/180)) - (m), 2)) + (2 * (gravedad*math.sin(math.pi/36)) * (
                    ((m) * x2) - y2))) / (pow(vi, 2) * math.cos(float(an*math.pi/180)) * math.cos(float(an*math.pi/180))))))) / (gravedad*math.sin(math.pi/36))))

        ypos = (m)*(xpos) - ((m)*(x2)) + (y2)

        resultText.insert(END, "LANDING RESULTS:")
        resultText.insert(END, "\nAngle: " + str(an))
        resultText.insert(END, "\nVelicity: " + str(vi))
        resultText.insert(END, "\nSlope: " + str(round(m,2)))
        resultText.insert(END, "\nPX: " + str(round(xpos,2)))
        resultText.insert(END, "\nPY: " + str(round(ypos,2)))

#____________________________________________________________________________

calculateButton = Button(frame3, text = "CALCULATE LANDING", command = calculo)
calculateButton.config(font=('Impact', 20), background = "#273746", foreground = "white", width = 25)
calculateButton.grid(padx = 10, pady = 30)
calculateButton.bind("<Enter>", on_enter)
calculateButton.bind("<Leave>", on_leave)

resultText = Text(frame3)
resultText.config(font=('Courier', 12), background = "#D4D6DB", foreground = "#343434", width = 40)
resultText.grid(padx = 10, pady = 0)
root.mainloop()

