# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character('esolang enjoyer', kind=nvl)

define m = Character('mentor', kind=nvl)

define g = Character('guard', kind=nvl)

define v = Character('vendor', kind=nvl)

define r = Character('receptionist', kind=nvl)

define u = Character('[yourname]', kind=nvl)

define b = Character('Becky', kind=nvl)

default yourname = "Wren"

default lollypops = 0

default money = 50

default room = 0

define narrator = nvl_narrator

define menu = nvl_menu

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

    nvl clear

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

label a:
    "I don't understand any of that..."

    g "You don't need to, not yet."

    "But none of that made sense!"

    g "It doesn't have to right now."

    "WHAT DO YOU MEAN????"

    g "Give it some time."

    "..."

    "Fine."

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

    v "Yes! I'm Taffy, we have the best maps and directions! Do you need any help getting around?"

    "Oh yea, I was just wondering..."

menu:
    "Note: You will not be able to go back after this point."

    "Shops":
        jump shops

    "Ask about history":
        jump history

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

    v "*pulls out map*"

    v "So you see us, right here?"

    v "This is just the entrance section, good job finding me and not the silly stuff they try to sell travellers."

    v "Just north is all the expensive food stalls, they get a lot of traffic even if a lot of them are quite trash."

    v "There's way better food slightly west of those, but no one seems to know that."

    v "Tools and armory and all that stuff is a lil east of where we are."

    v "Honestly it doesn't matter too much, the stalls just pop up anywhere."

    v "So go wherever you like!"

    "Ok, thank you!"

    "Hey, by the way, do you know anything about a \"main character\"?"

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

    jump inn

label history:
    "Can you tell me about this place? The last person I asked was very unhelpful."

    v "Sure! What about it?"

    "How big is it?"

    v "Well, it's about two and a half day's walk from one side to the other, although east to west is about 3 days."

    v "*Pulls out map*"

    v "We're shaped like this!"

    v "I'm not sure how we came to be like this, but it was surely not without turbulent battles."

    v "Anything else to ask?"

    "How many people live here?"

    v "I'm not sure. I'd guess in the high hundreds of thousands. People move around a lot, especially here."

    "Ok, cool."

    "I had one more thing I wanted to ask!"

    v "Go ahead!"

    jump stay

label stay:
    "Do you know where the places to stay are at? It'll be night pretty soon."

    v "Depends."

    v "*map noises*"
    
    v "The nicer places are northwest, near the Royal Gardens, but the cheaper places are just east of here."

    v "Oh and of course there's the streets but there's no way you're staying there, right?"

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
    "Where can I find the library? This place seems very interesting, I would love to learn about it's history!"

    v "We have a couple, actually!"

    v "The big one is the City library, which is pretty far north of here"

    v "There are some smaller ones too, but the City library had the most books and resources, so it's best to seek there."

    "Oh, ok, thank you!"

    "Hey, by the way, do you know anything about a \"main character\"?"

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

    "Hey, by the way,"

    jump stay

label sightseeing:
    "I heard this place had interesting places and landmarks!"

    v "We do! There's the Museum of the Unknown Thing, must see if you appreciate the unappreciatable."

    v "There's also the Tower of Incomprehensible tall, and the Square Building with Five Right Turns, but what you're looking for is the Museum."

    "The names don't make any sense..."

    v "Sure they do!"

    "*Thinking noises*"

    "I will accept and process this later."

    "Where is the Museum?"

    v "It's east of the Leader's Square, then north past the Singing Monks."

    "Pease write that down."

    v "*Pulls out map*"

    v "*Pulls out charcoal stick*"

    v "Yeah, so it's just here, up here, around there, go straight and turn left and keep going!"

    "Thanks!"

    "Hey, by the way, do you know anything about a \"main character\"?"

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

    "Thank you, Taffy!"

    v "No problem! Pleased I could help you!"

    v "By the way, what's your name?"

    $ yourname = renpy.input("Set your name")

    $ yourname = yourname.strip()

    if yourname == "":
        $ yourname="Wren"

    v "Well it was nice meeting you, [yourname]!"

    scene streets

    "It's getting a bit dark, so it's best to find a place to stay for the night before heading out to that museum."

    "You check your pockets for money, and you have about a day's pay, which should be enough for a room overnight."

    jump inn

label housed:
    "You know what, that would be very much appreciated!"

    v "Alright, since it's almost closing time, just wait here for about a half-hour."

    v "I might have to ask you to pack up, you fine with that?"

    "Sure, that sounds fair."

    v "Feel free to go walk around or something, I'm not trapping you here."

    "Hey, by the way, do you know anything about a \"main character\"?"

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

    "You take a good minute to absorb the layout and composition of the market."

    "There was a mix of small stands and bigger store buildings. The stalls seemed to have more people, maybe because they were cheaper."

    "Most of them had a decent amount of people in it, nice to see a thriving economy."

    "You spent a bit walking around among the business of the market, being careful not to stray too far from the vendor."

    scene vendor

    v "Alright, I'm just about done here, just put that box over there for me."

    "On it boss!"

    "45 minutes later"

    v "Alright, we're just about done here, let's go."

    "You follow Taffy down a winding series of roads and streets and small shortcuts between buildings, all while both of you carry a noteworthy amount of things."

    "The walk seems to go on forever, but hey, at least you get a chance to look at everything."

    "The roads were paved for most of it, although there were frequent dirt paths. The houses seemed to never end, and the milticoloured ceramic rooftops seemed to extend forever."

    "Finally you stop in front of a building that looked very much like the rest, thin and tall, with two stories and windows that seemed just a little too high up."

    v "Here we are!"

    v "Welcome to my humble abode, or whatever they say."

    v "I inhereted this house from my parents! Who got it from their parents! Who got it from their parents! Who got it from their-"

    "You immediately zone out, and start noticing the small row of plants to the right of the door."

    v "Who got it from a long and expensive legal battle, who got it from their friend, who got it from winning the legendary battle of Khe!"

    v "That's only around 50 generations back, but you get the point."

    "Cool, what's that plant?"

    v "Oh that? Those are just creeping vines. Although they don't seem to creep or vine very well."

    v "Look, I'm not too good at plants, I'm not a plant person, but you can ask Becky, who's probably upstairs trying to build a flying tortise."

    "That's... cool."

    v "Oh no, I was making stuff up, I have no idea what she's actually doing, but it's probably something weird and interesting!"

    v "C'mon."

    scene house

    show vendor standing

    v "Here is our main room, it's pretty messy because we were working on something."

    show Becky happy

    v "Hey, I picked up a stray, don't mind me."

    b "Oh cool. How long are they staying for?"

    v "Just for the night. Ain't that right, [yourname]?"

    v "Oh, right, I forgot to introduce you two to each other."

    v "Becky, this is [yourname]. [yourname], this is Becky."

    v "I assumed you were here on some sort of quest, so I figured it was a good idea to help you with whatever you're trying to achieve."

    b "Hello. I make things. Sometimes they work."

    v "Yeah!"

    v "Before we waste any more time, let me show you where you'll be staying."

    scene upstairs

    v "It's not that big of a room, but it's free so you better not complain about it."

    "It's actually pretty nice, thank you!"

    v "No problem. The mattress is a little small, whatever, you'll be fine."

    v "Dinner is soon, and we always have too much food, so feel free to eat as much as you like."

    v "You can go wonder outside if you want, but be aware that the streets are very very confusing. I can't get you back if you don't find your way back!"

    $ room = 1

menu:
    "Stay here":
        jump here

    "Go out":
        jump explore

label here:
    "Yeah, I don't trust myself to do that."

    v "Wise choice!"

    v "You can just hang around, maybe find Becky with whatever she's up to."


label homeless:
    "It's fine, I'll find a way."

    "Alright, if you insist!"

    "Hey, by the way, do you know anything about a \"main character\"?"

    v "A what?"

    "I'm not sure, I was told to find someone like that."

    v "I don't know anything about that, sorry."

    "Guess I'll keep looking."

    scene streets

    "You wonder where you can stay."

    "Checking your pockets, you remember you actually do have some cash on hand, about $[money]."

    "That should be enough."

    jump inn

label inn:

    scene inn

    "Walking through the stalls, your eye catches on a faded sign, where faint text could be made out that said \"Inn\", next to the symbol of a deer."

    "You push the doors aside, a little scared, and get greeted with the faint smell of beeswax candles and  old books."

    "There's a small table at the end of the corridor in front of you, with what looked like a receptionist sitting behind."

    "Hello?"

    show receptionist happy

    r "Welcome to the Cervid Chalet!"

    "Wait... but aren't Chalets alpine? Were clearly in a vaguely Asian setting, how does this work?"

    r "Next you're going to ask how we're all speaking in English!"

    "Good point, how is that? And why are all the signs English too?"

    r "You know how Tolkien puts that translation thing at the beginning of his books?"

    "The blatancy of these obvious anachronisms is getting concerning."

    r "You're missing my point! This is an artistic endeavour, and so the relevant literary tools will be used to match!"

    "..."

    "Noted."

    "But why Cervid? I don't think many people would realise that cervid means deer."

    r "Atmosphere, dear."

    "I see."

    "Anyways, I'm looking for a place to spend the night, is this the right place?"

    r "It is!"

    r "Since it's only a day to Cwejnes, we're offering a fifty percent discount on second level rooms and below!"

    r "Sorry, I haven't explained our system yet."

    "Wait, what's Cwejnes?"

    r "It's the biggest thing ever, how have you not heard of it?"

    "I'm... not from here."

    r "But surely you would have heard something??"

    "Apparently not, I did travel a really long way here."

    r "I guess that would make sense."

    r "Every year, our city hosts an event to try and figure out the meaning behing the Unknown Thing."

    r "You know, the reason they made the Museum of the Unknown Thing."

    r  "They have been doing this for 1200 years."

    "So how does the festival work?"

    r "Well, they put up banners and things, blue and yellow, the colours of the Unknown Thing, and people have their festivities and all that,"

    r "But the thing everyone looks forward to is the Witnessing, where people will line up to try and be the one to decipher it!"

    r "It's very exciting, everyone comes to watch it, they even move the walls aside so more people can see it!"

    "They... nevermind."

    "Would I be able to participate?"

    r "There's no reason you won't! Sure the line gets really long, but they do tend to bias towards new people, because maybe you could be the one to unlock the mystery of the Unknown Thing!"

    "How exciting!"

    r "Yes, I know!"

    r "Anyways, what room would you like? We have a couple on the first floor and few on the second, but if you want third floor or up, the only room we have is here, on floor 5."

    "Well, I don't need the best room, I just need a place to stay, what's the cheapest option you have?"

    r "That'll be the floor one room, furthest from the street. Are you sure you don't want a better room? It's not much more."

    r "It's around $20 for the cheap one and for $2 more you get a roadside view, and a way better bed."

menu:
    "Cheap room":
        jump cheap

    "Slightly better room":
        jump notcheap

label cheap:
    "I think the cheaper one sounds fine."

    r "Fair, I mean it's not too bad for the price, we do pride ourselves for having the best value."

    $ money -= 20

    $ room = 2

    "You now have $[money]."

    r "Your room's just down the hallway, last one to the left."

    "Fantastic, thanks."

    "Hey by the way, have you heard any news about a \"main character\"?"

    r "No, I haven't, sorry. I'll update you if I do!"

    "Alright, thank you!"

    scene cheaproom

    "Arriving at your room, you look and see that it isn't too bad. The decoration is minimal, but it didn't feel cramped."

    "The bed sits neatly against the left wall, with the window on the opposite side. There's a small desk on the far side, and a little stool next to it."

    "The bed itself looks pretty nice. The blanked is soft, and the mattress and pillow aren't too firm."

    "The faint smell of wood filled the entire room, presenting a calm sort of feeling."

label notcheap:
    "I have enough money, I'll get the slightly better room."

    r "Great choice, I think it's really good for the money, we promise you won't regret this!"

    $ money -= 22

    $ room = 3

    "You now have $[money]."

    r "Your room's upstairs just over there, it'll be the third one to the left."

    "Fantastic, thanks."

    "Hey by the way, have you heard any news about a \"main character\"?"

    r "No, I haven't, sorry. I'll update you if I do!"

    "Alright, thank you!"

    scene notcheaproom

    "Arriving at your room, you immediately notice the quilted patchwork of the bed. It feels soft and well-loved, and the walls were painted a soft shade of mauve."

    ""

    # This ends the game.

    return



