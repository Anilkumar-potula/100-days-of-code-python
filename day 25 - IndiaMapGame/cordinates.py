# Program to get the co-ordinates of the states. Run the program and click on the states to get the state co-ordinates.
import turtle

screen = turtle.Screen()
screen.title("India States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)


def get_coor(x, y):
    print(x, y)


screen = turtle.Screen()

turtle.onscreenclick(get_coor)
screen.mainloop()
