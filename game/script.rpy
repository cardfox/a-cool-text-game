# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("esolang enjoyer")

define m = Character("mentor")

define g = Character("guard")

define v = Character("vendor")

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

    e "This is dialogue."
    
    e "I am saying this first and foremost to increase the time spent working on this RenPy project,"

    e "But also to establish a sense of connection between us and you."

    e "Now I will se if hackatime works as intended."

    e "News: hackatime works!!!"
    
    e "This is a good signs, and I hope nothing will go wrong as progress is made on this journey."

    e "I need to just quote myself real quick: \"sometimes life gives you pineapples when you really wanted grapes, and that's ok.\""

    e "Anyhow, somethin's about to happen, so you can either have one lollypop or two lollypops. This isn't that important."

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

    e "You now have [[[lollypops]] lollypops."

    e "Alright, now for some overly and overtly dense worldbuilding!"

    e "jk I'll try keep it short"

    e ""

    e "This world is not your own."

    e "This world is unlike your own."

    e "This world, unlike yours, has a main character."

    e "Find them."

    scene bg outside

    show mentor serious

    m "Hello, small child."

    ":<"

    m "Many come through these gates, be it for fame or for fortune."

    m "You seem quite..."

    m "different."

    m "Whatever, it's probably nothing."

    m "Feel free to have a look around!"

label look:

menu:
    "What a nice entry building, must've been a pain for whoever constructed them"

    "Ogle the wall structures":
        jump wall

    "Gaze at the passerbys":
        jump gaze
    
    "Ask entryperson about history":
        jump ask

    "Walk through and enter the gates":
        jump go

label wall:
    "Granite bricks extend many stories up, guarding the fortified city against any and all invaders."

    "Merlons covered the tops of the walls, crenels regularly creating gaps for arrows, spears, bazookas, and whatever technology they use here."
    jump look

label gaze:
    "Cloaks and dresses of a vague asian origin float by you, seemingly oblivious to the weird kid dressed in white tees and jorts standing strangely among this peculiar crowd."
    jump look

label ask:
    "Hello"
    g "Hello."
    "What's this place?"
    g "It is the Origin, also known as Tegrat."
    "Origin? Tegrat?"
    g "It is a place of beginnings and of endings, of great joy and greater sorrows, where one may seek but not find, where one may listen but not hear."

menu:
    "This makes no sense.":
        jump a

    "I don't understand...":
        jump b

    "WHAT.":
        jump c

label a:
    g "It doesn't have to right now."
    jump look

label b:
    g "You don't need to, not yet."
    jump look

label c:
    g "Give it some time."
    jump look

label go:
    "You walk in through a doorway that looks like brass."

    "Brass? But brass isn't that strong, surely it must be something else?"

    "Strange."

    scene streets

    v "Highest quality dies! Make your work stand out!"

    v "The softest cakes! The creamiest tarts!"

    v "Guides! Directions! Maps of Tegrat!"

    "Maps..."

    "Could prove useful."

    scene maps

    show vendor happy

    "Hey, you sell maps, right?"

    v "Yes yes, we have the best maps and directions! Do you need any help getting around?"

    "Oh yea, I was just wondering..."

menu:
    "Note: You will not be able to go back after this point."

    "Shops":
        jump shops
    
    "Places to stay":
        jump stay

    "Library":
        jump library

    "Sightseeing":
        jump sightseeing

label shops:
    "Where are all the shops?"

    v "Darling, you're here already..."
    
    v "This is the grand market, it's as big as it gets!"

    v "Have a look around, it has everything you would ever need, and then some!"
    
    "Oh, I see."

    "Are the sections for different things?"

    v "<pulls out map>"

    v "So you see us, right here?"

    v "This is just the entrance section, good job finding me and not the silly stuff they try to sell travellers."

    v "Just north is all the expensive food stalls, although a lot of them are quite trash."

    v "There's way better food slightly west of those, but you wouldn't know that by looking, hah."

    v "The stores selling tools and armory and all that stuff is east of where we are."

    v "But so many stores just go anywhere, finding space is hard."

    v "So go wherever you like!"

    "Ok, thank you!"

    "Hey, by the way, do you know anything about a \"main character\""?

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

label stay:
    "Do you know where the places to stay are at? It'll be night pretty soon."

    v "Depends."

    v "*pulls out map*"
    
    v "The nicer places are northwest, near the Royal Gardens, but the cheaper places are just east of here."

    v "Oh and ofc there's the streets but there's no way you're staying there, right?"

    v "Right?"

    v "..."

    v "Look. If you need a place to stay, I have a spare room."
    
    v "I'm warning you now though, if you so much as scratch the bed, I'm feeding you to the cows."

    "uh..."

menu:
    "Accept housing offer":
        jump housed
    
    "Decline and fend for yourself":
        jump homeless

label library:
    "Where can I find the library? This place seems very interesting, I would love to know about it's history!"

    v "We have a couple, actually!"

    v "The big one is the City library, which is pretty far north of here"

    v "There are some smaller ones too, but the City library had the most books and resources, so it's best to seek there."

    "Oh, ok, thank you!"

    "Hey, by the way, do you know anything about a \"main character\""?

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

label sightseeing:
    "I heard this place had interesting places and landmarks!"

    v "We do! There's the Museum of the Unknown Thing, must see if you appreciate the unappreciatable."

    v "There's also the Tower of Incomprehensible tall, and the Square Building with Five Right Turns, but what you're looking for is the Museum."

    "The names don't make any sense..."

    v "Sure they do!"

    "<Thinking noises>"

    "I will accept and process this later."

    "Where is the Museum?"

    v "It's east of the Leader's Square, then north past the Singing Monks."

    "Pease write that down."

    v "<Pulls out map>"

    v "<Pulls out charcoal stick>"

    v "Yeah, so it's just here, up here, around there, go straight and turn left and keep going!"

    "Thanks!"

    "Hey, by the way, do you know anything about a \"main character\""?

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

label housed:
    "You know what, sounds good to me!"

    v "Alright, since it's almost closing time, just wait here for about a half-hour."

    v "I might have to ask you to pack up, you fine with that?"

    "Sure, that sounds fair."

    v "Feel free to go walk around or something, I'm not trapping you here."

    "Hey, by the way, do you know anything about a \"main character\""?

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

    "You take a good minute to absorb the layout and composition of the market."

    "There was a mix of small stands and bigger store buildings. The stalls seemed to have more people, maybe because they were cheaper."

    "Most of them had a decent amount of people in it, nice to see a thriving economy."

label homeless:
    "It's fine, I'll find a way."

    "Alright, if you insist!"

    "Hey, by the way, do you know anything about a \"main character\""?

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

    scene streets

    "You wonder where you can stay."

    "Checking your pockets, you remember you actually do have some cash on hand, about a day's worth of pay."

    "That should be enough."


    # This ends the game.

    return



