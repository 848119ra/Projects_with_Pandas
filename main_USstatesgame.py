import turtle
import pandas

# Make screen object from Screen class in turtle library
screen = turtle.Screen()
screen.title("US states game")

# upload the image of the states file
image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)
data = pandas.read_csv("50_states.csv")
states_list = data["state"].to_list()
guessed_states = []


while len(guessed_states) < 50:
    answer_state = screen.textinput(title=f"{len(guessed_states)}/50 States Correct", prompt="What is another state's name?")
    answer_state_name = answer_state.title()

    if answer_state_name == "Exit":
            missed_states = []
            for state in states_list:
                 if state not in guessed_states:
                      missed_states.append(state)

            # Create data frame from our missed data
            new_data = pandas.DataFrame(missed_states)
            # Make csv file from missed states for learning purpose of the game
            new_data.to_csv("states_to_learn.csv")

            break
    
    # Check if the entered name of state in the names in 50_states.csv
    if answer_state_name in states_list:
        guessed_states.append(answer_state_name)
        # Crate a turtle object
        t = turtle.Turtle()
        # Hide turtle shape
        t.hideturtle()
        # no drawing
        t.penup()
        # Pull out the row of the answered state from data file
        state_data = data[data.state == answer_state_name]
        # To go to a particular locatio
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(answer_state_name)

# Generate csv file which contains the names of states which have not
# been guessed by the user when they exit the game.

  



# If answer_state_name is one of the names of states in 50_states.csv
# If they got it right
# Create a turtle to write the name of the state at the states's x and y 
#  coordinates

# screen.exitonclick()