# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("esolang enjoyer")

define m = Character("mentor")

default lollypops = 0


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "esolang enjoyer happy.png" to the images
    # directory.

    show esolang enjoyer happy

    # These display lines of dialogue.

    e "this is dialogue, I'm saying this to increase the time spent working on this RenPy project."

    e "I'm doing this so I can see if Hackatime is working!"

    e "Breaking news: hackatime works!!!"

    e "this is a good sign, surely nothing else will go terribly wrong during my adventure through RenPy coding!"

    e "lemme quote myself real quick: \"sometimes life gives you pineapples when you really wanted grapes, and that's ok.\""

    e "anyhow, somethin's about to happen, so you can either have one lollypop or two lollypops. This isn't that important."

menu:

    "one lollypop":
        jump one
    
    "two lollypops":
        jump two

label one:
    "ok, here's one lollypop!"
    $ lollypops += 1
    jump pops

label two:
    "ok, here's two lollypops!"
    $ lollypops += 2
    jump pops

label pops:

    e "you now have [[[lollypops]] lollypops!"

    e "Alright, now for some overly and overtly dense worldbuilding!"

    e "just kidding I'll try keep it short"

    e "..."

    e "This world is not your own."

    e "This world is unlike your own."

    e "This world, unlike yours, has a main character."

    e "Find them."

    scene bg outside

    show mentor serious

    m "Greetings, new one."

    m "Many come through these gates, be it for fame or for fortune."

    m "You seem quite..."

    m "different."

    m "Whatever, it's probably nothing."

    m "Feel free to have a look around!"

label look:

menu:
    "What a nice entry building, mustve been a pain for whoever constructed them"

    "Ogle the wall structures":
        jump wall

    "Gaze at the passerbys":
        jump gaze
    
    "Ask entryperson about history":
        jump ask

    "Walk through and enter the gates":
        jump go

label wall:
    "abc"
    jump look

label gaze:
    "abc"
    jump look

label ask:
    "abc"
    jump look

label go:
    "you go in."


    # This ends the game.

    return
