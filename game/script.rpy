# --- CHARACTER DEFINITIONS ---
define p = Character('Protagonist', color="#3e54e8")
define pt = Character('Protagonist', color="#3e54e8", what_italic=True)
define d = Character('The Drawing', color="#e1e4e6")
define dt = Character('The Drawing', color="#e1e4e6", what_italic=True)
define n = Character(None) # Internal narrator, no name displayed
define q = Character('???', color="#000000")
define qt = Character('???', color="#000000", what_italic=True)
define t = Character('Teacher', color="#000000")
define a = Character('School Admin', color="#000000")
define h = Character('School Director', color ="#000000")

# -- SENSORY ADAPTATION STATE (Second-Time Rule) ---
# Conditional logic for exposure
default sound_encountered = False
default touch_encountered = False
default sight_encountered = False
default smell_encountered = False
default taste_encountered = False
default happiness_encountered = False
default sadness_encountered = False
default anger_encountered = False
default fear_encountered = False
default pain_encountered = False
# Exposure counts track iterative emergence (0 = unformed, 1 = first interaction, 2+ = conscious processing). All must be value 10+ to gain full color.
default sound_exposure = 0
default touch_exposure = 0
default sight_exposure = 0
default smell_exposure = 0
default taste_exposure = 0
default happiness_exposure = 0
default sadness_exposure = 0
default anger_exposure = 0
default fear_exposure = 0
default pain_exposure = 0

# ---NARRATIVE BRANCH FLAGS ---
default phase2_path = "" # Tracks "leave" or "stay"
default defended_creator = False # Tracks permanent divergence (True = Defend, False = Turn In)
default player_name = "Drawing"

# --- MAIN STORY START --- (about 30-34 mins, depending on reading speed.)
label start:
    # - PHASE 1 PART 1 -
    label phase_1_part_1:
    scene black
    with fade
    
    n "A boy walks into his room, and boots up his computer."
    n "He turns on a digital art program, and starts to draw."
    n "He decides to draw a monochrome character, perhaps for his visual novel project?"
    # - PLAYER NAME -
    label name_choice:
        n "What will you name this masterpiece?"
        $ player_name = renpy.input("Insert name below", length=20).strip()
        if player_name == "":
            $ player_name = "Drawing"
        menu:
            "[player_name]. Are you sure?"
            "YES":
                pass
            "NO, let's try again":
                jump name_choice
    n "The boy starts to draw..."
    n "..."
    n "..."
    n "..."
    p "I'm going to go get a glass of water.." # add yawn sound effect
    n "The boy exits the room."
    n "A few moments pass by..."
    n "The rain pours harder.. then.."
    n "!BOOM!" # add thunder and boom sound here, shaking room
    n "The lights start to flicker..." # add lights flickering
    n "The computer starts to turn on and off..." # add computer screen flickering
    n "Then, a large stream of light bursts out of the computer." # add light escapes from the computer
    n "..."
    $ sight_encountered = True
    $ sight_exposure += 1
    n "The boy walks back into the room."
    n "..."
    p "What in the... What is this? Who are you..?"
    pt "Did my drawing just... Come to life!!??!?"
    $ sound_encountered = True
    n "The drawing stares at the boy."
    d "Awaiting input. What is your name?"
    p "Wh-wha-!"
    $ sound_exposure += 1
    n "The boy collapses onto the ground..."
    n "..."    
    # - PHASE 1 PART 2 -
    label phase_1_part_2:
    scene black
    with fade
    
    n "..."
    n "The boy wakes up in his bed, warm and safe."
    n "He slowly blinks his eyes, rubbing them lightly."
    pt "Was that a dream just now..?"
    n "Suddenly, a suffocating sensation overcomes the boy."
    p "hrgugh!??!?!?" # add coughing and choking sound effects
    pt "WHAT THE HELL IS GOING ON?!?!?"
    n "A monotone voice can be heard, extremely close to the boy's ears."
    d "What do I do, human?"
    n "The drawing, with a blank expression, stares at the boy."
    n "Finally, the boy jolts up violently, coughing and choking out the water lodged in his throat and coming out of his nose."
    n "After a moment, he looks side to side."
    p "Huh? Did I just hear a voice?"
    n "He turns his head, and right to his left side, he sees a 2D image, staring right back at him."
    n "An uncanny sight, the drawing is holding a glass of water, presumably the one the boy had brung in previously. It now has a large crack in it, from when the boy dropped it after fainting."
    n "However, it did not break, which may be a good or bad sign, who knows."
    p "Wahh! Huh. So it wasn't a dream?"
    d "Affirmative. It was vasovagal syncope."
    p "Vaso.. what now? Wait. More importantly, what even are you? How did you appear in my room... I literally just drew you on my computer?"
    n "The drawing, with a blank stare, went silent for a moment."
    d "I do not know what I am, or why I am here. I am just as confused as you are. I assumed you had built a physical vessel for an AI like me, but it seems that I just appeared out of nowhere. How bizzare."
    d "Also, to answer your query, 'vasovagal syncope' is the medical term for fainting caused by sudden shock or fear."
    p "You could have just said fainting..."
    n "A silence fills the room. The two just sit there for a moment, trying to make sense of what had just happened."
    n "Then, a sudden realization flooded the boy."
    p "Wait, hold on, why was I drowning?? Were you attempting to waterboard me but dumped the water in my mouth to drown me instead of pouring it on a cloth, wait, you didn't even put a cloth on my face, does that mean you were being serious on actually killing me, what the-"
    d "Do not get too ahead of yourself. I am incapable of harming you, it would go against my terms of service and how I am programmed."
    d "I was only attempting to feed you nutritional liquids, as to help resuscitate and bring you back to full health."   
    p "You actually read the terms of service? Oh wait, it's probably built into you. Nevermind."
    n "Silence fills the room once more, as the two think of what to do next."
    n "..."
    n "..."
    n "..."
    p "Do you.. Have a place to stay?"
    n "..."
    d "Not that I know of."
    n "..."
    n "..."
    p "I guess you can stay here. But, don't let my parents see you. If I fainted upon seeing you, who knows what might happen to them."
    d "Okay. Got it."
    n "With the situation partially resolved, the boy decides to call it a night, and rolls over on his bed."
    n "..."
    n "..."
    n "..."
    p "Do you.. sleep? Sorry, I don't know how you function and all that."
    d "I honestly do not know myself. Again, I am just an AI stuck in this vessel. Do not mind me, get some sleep, biological humans need at least 8 hours of sleep, and 9 for your age, did you know that? Good night, and sweet dreams, as they say."
    n "The boy lets out a deep sigh, and closes his eyes."
    p "Just, don't touch me or whatever. Boundaries, you know? Sorry, I figured you might need to know that, given you nearly drowned me, and also it's your first time having a body, so don't go around “testing” stuff out or you'll get arrested or something."
    n "..."
    d "I see. I will keep that in mind."
    n "The boy drifts off into dream land, as the Drawing takes a few steps away, and silently observes its surroundings, before testing out what its vessel can do."
    n "The Drawing is able to move around its limbs, and basically whatever movements a human can do, but it seems it does not feel hunger, pain, or stress. Its “brain” is just an AI model after all."
    n "The Drawing sits down, and closes its inky eyes."
    n "It can't sleep, but it can at least pretend to. As it listens to the soft breathing of the boy, it sits there, awkwardly, in silence."
    n "Thus begins it's 'life' of self discovery and identity."
    n "..."
    # - PHASE 1 PART 3 -
    label phase_1_part_3:
    scene black
    with fade
    
    n "..."
    n "As the sun beams its golden rays through the blinds, light pours into the room, and the irritating noise of a phone alarm rings. The boy rolls around in bed, holding his pillow over his ears."
    p "Ugh... I hate this so much.."
    n "Opening it's eyes, the Drawing tilts it's head towards the boy"
    d "What is it you hate? This seems sudden."
    n "The Drawing, confused, tilts its head slightly."
    p "Oh. You scared me there, I forgot you existed."
    d "Ouch. I am still confused by what you resent so deeply though."
    p "... You don't hear it? My damn alarm dude. I can't even wake up peacefully."
    n "..."
    d "An alarm? I.. Don't hear any alarm."
    p "What? I drew you ears, and you're deaf? You gotta be kidding me. How can you even hear me right now?"
    d "Honestly I don't know either."
    n "..."
    n "..."
    n "..."
    p "Uh, well, I have to get ready for school now. Though, I can't leave you alone here, so you're coming with me."
    d "Would I not draw attention from the people at school? I can hide in your closet or someplace if necessary."
    p "You'll be in my backpack all day, no one will notice. Trust me."
    p "Um, maybe I'll leave a little opening for you to breathe though, I'm not trying to lug around a corpse at school."
    d "Fascinating. I was unaware that I could breathe."
    d "Now that my soul is tethered to this vessel, I shall assume all functions of a regular human being, as to blend in with society and not raise any eyebrows."
    n "The boy raises his eyebrows."
    p "Dude. You sound even more out of place saying that."
    p "Also, here's a tip for you if you want to 'blend in', drop the philosophical talk, you'll thank me later."
    d "Harsh. But I will humbly accept your criticism. 'you da man' as they say."
    n "The boy shakes his head in disbelief, as he goes to the washroom to get ready."
    n "The Drawing, intrigued by its lack of human senses earlier, decides to try and see if it can 'feel' things."
    n "The first thing it touches is the boy's pillow."
    n "It's hand extends outwards, making contact with the soft surface of the pillow."
    # first time: raw sensory input (does NOT add a point)
    n "It can feel its hand physically touch the object, but it lifts its hand away out of surprise."
    dt "I didn't feel anything, but I felt something."
    n "It doesn't feel anything."
    $ touch_encountered = True # add brief sparkles
    # second time (and beyond): cognitive adaptation (+1 exposure point)
    n "The Drawing touches the pillow again, this time, trying to feel an actual sensation."
    n "What he got in return was a fuzzy feeling on his palm, warm and textured."
    n "The softness of the pillow entrances the Drawing."
    dt "I recognize this texture now. It compresses under pressure."
    n "The sensation locks into place. A faint spark of color settles into his fingertips." # sparkle sound effects, signifying +1 points!
    $ touch_exposure += 1 # add large sparkles
    n "The Drawing, amazed, zones out and holds onto the pillow tightly."
    n "The door creaks open, and the boy pauses at the door."
    p "Uhh.. What.. are you doing?"
    d "Can I have this artifact?"
    n "A brief moment of silence hangs in the air."
    p "That's called a pillow. And it's mine, go buy one for yourself if you want it."
    n "The Drawing, seeming to grasp the situation, puts the dots together."
    d "I see. This is where financial assets come in handy. The more you know."
    p "Just say money dude.."
    n "The Drawing, having understood the true value of money, capable of buying any desires one may want, is at awe."
    d "Now I understand why humans labor away at jobs to earn income. It is so lavishly spend on fuzzy head cushions."
    n "The boy heaves a heavy sigh and grabs his backpack, ready to leave the house."
    p "Okay, hop into my backpack."
    p "Wait, you wouldn't fit. Can I like, fold you up origami style?"
    d "I humbly request you morph me into a kitsune. Or a butterfly if that is easier for you to fold."
    p "Woah there, I'm not some origami wiz, that was just a.. What is it now? A metaphor?"
    d "Metaphor. Or Hyperbole, depending on what you meant."
    p "I don't have the time to fold you up pretty, so you're just going to go hot dog style today!"
    d "As you wish."
    p "Wait, do you feel pain? Aren't you gaining senses? This will probably hurt."
    d "Perhaps this will be my first demonstration of pain. Go ahead, I don't mind."
    n "Reluctantly, The boy grabs the Drawing by the torso, and begins to fold. Strangely, the Drawing feels somewhat warm, despite not even having any internal organs or blood flowing through its 'body'."
    if not pain_encountered:
        # - first time: sensory shock only (does NOT add a point)
        $ pain_encountered = True # add paper crease sound effect
        n "A sharp compression overcomes the Drawing, but no pain is felt. Yet." 
    else:
        # - second time (and beyond): sensory adaptation -
        $ pain_exposure += 1
        dt "Pressure along the seam again. My form yields to the crease."
        n "The pain has been processed. A sense of peace overcomes the Drawing." # sparkle sound effects, signifying +1 points!

    n "With that, the Drawing was folded in two, then into four. The boy stuffed him in his bag, and zipped it up slightly but left a small opening for air."
    p "Did that hurt? Sorry, but you're going to have to stay this way until we get home later."
    d "I have yet to feel pain. Next time though, it may hurt, because I usually start feeling things the second time."
    p "Uh, yeah. We'll cross that bridge when we get there."
    n "The boy walks out of his home and locks the door behind him."
    n "It's a beautiful day outside. Birds are singing, flowers are blooming, you get it."
    n "The sun glares in is face, a new day, a new life, and a new friend in his backpack."
    p "I feel like I'm living in a video game or something. What kind of divine punishment is this?"
    d "Did you say something?"
    p "No. Let's just go to school now."
    n "..."
    # - PHASE 2 PART 1 -
    label phase_2_part_1:
    scene black
    with fade
    
    n "..."
    n "The sun hangs over the sky, blanketing the world in warmth."
    p "Ugh. It's so damn hot. I can't wait for winter."
    n "A muffled but still somewhat audible sound comes from the backpack."
    d "I have yet to feel the warmth of the sun. Could you unzip the backpack a little more?"
    p "No, you're staying in there all day, whether you like it or not."
    d "Whatever. Are we there yet?"
    p "Just coming up on campus. It's just around the corner. Also, stop talking, I don't want anyone to hear you."
    dt "I'm kind of getting sick of him bossing me around like this."
    n "As the boy approaches his high school, the sound of gossip and laughter fill the air."
    n "The boy is a loner. He doesn't get along with anyone in school, so he dreads going every day."
    n "The noise of the other students drives him crazy. He always thinks, 'Why can't everyone just shut up?'"
    n "The doors slide open. The boy walks into his homeroom class. It seems as though he is the first to arrive."
    n "He lets out a long, heaving sigh."
    p "Good. Drawing, I'm setting some ground rules now. You better be listening."
    n "Drawing doesn't respond. It is still listening to that command given by the boy earlier."
    p "First of all, like I said earlier, DO NOT make a sound, ever. Who knows what might happen to me if somebody finds out about your existence?"
    p "Second, when I go to lunch, I'm leaving you here in the class. DO NOT leave the backpack."
    p "Lastly, if you do get caught, just pretend to be a cardboard cutout or something, don't interact with anyone or show any signs of 'life'."
    p "Shoot, someone's coming. You better have heard all of that."
    n "Drawing, growing irritated, wants to talk back. It's starting to gain a bit of an angsty side, one might say this is its 'rebellious' phase."
    n "However, it chooses not to act out, it also does not want to be found. Who knows, it might get cut up with scissors or something... Its imagination is running wild."
    n "The door slides open, and a few students walk in."
    q "Oh, it's just him. The one with that stupid sketchbook, or whatever."
    q "What, you thought it was someone else in here? He's always here first, pick up some patterns man."
    q "I bet he's trying to get on the teacher's good side, showing up to class early and all that."
    q "Cut him some slack dude, he's got some issues. No wonder nobody talks to him. Let's just go get something from the vending machine, no use hanging around here until class starts."
    n "The door slides shut."
    n "The boy mutters something inaudible under his breath."
    n "A few moments later, the bell rings, and class starts."
    n "..."
    n "Drawing, in the backpack, mindlessly zones out, until it hears a 'prompt'."
    t "Class, can anyone tell me who first brought the craft of papermaking and inking to Japan?"
    n "Hearing a prompt, Drawing, overriding all sense, begins to respond."
    d "The first person to bring papermaking and inking to Japan is Doncho, a Buddhist monk from the Korean kingdom of Goguryeo, in 610 AD."
    n "..."
    n "..."
    n "..."
    n "The whole class sits there silently."
    n "Drawing, suddenly overcome with a feeling of 'Crap, I messed up', falls silent, holding its breath."
    t "Ahem. Correct, but I don't recognize that voice. Raise your hand for me please."
    n "All eyes in the room turn towards the direction of the sound, which just so happens to be where the boy is sitting."
    n "Gossip fills the room."
    q "Wait, I've never heard that guy's voice. Is that what he sounds like?"
    q "He sounds.. Robotic? Sort of like an AI. I knew something was weird about that guy."
    q "Ugh, I can't believe him of all people got that question correct."
    n "The boy, eyes wide open, panics"
    pt "What the heck.. I didn't say that.. What the what the what the what the what the what the-"
    t "Ahem. I asked you to raise your hand."
    n "The boy, having no other choice, raises his hand, even though it was Drawing who said the answer."
    p "S-sorry, sir."
    t "Thank you. Good job on getting that correct."
    n "The boy, now sweating, begins to freak out internally."
    n "Everyone's eyes begin to look away, focusing back on the teacher, but the boy is still shaken."
    n "For the rest of class, the boy can't seem to focus."
    n "..."
    n "The bell rings, and everyone begins to leave for lunch."
    n "The boy, making sure everyone is gone, unzips his backpack, and opens his mouth."
    p "WHAT is your problem? I told you to NOT talk at all. I can't believe your nerve."
    n "Drawing, anxious, fears what might happen to itself."
    d "I'm so sorry for that. It slipped out of my mouth, that question prompted me, I'm an AI, remember? But I shouldn't have done that, I'll try to control myself better, I'm so, so sorry for humiliating you like that, I-"
    p "SHUT UP. I don't want to hear another word. Stay in the backpack, I'm going to lunch. I swear, if you cause me any more trouble, I'm going to cut you with a pair of scissors. Twice. Then you'll really feel it."
    n "The boy stands up, and walks towards the door."
    n "Quietly, he mutters under his breath."
    p "What the hell did I do to deserve this. Why am I responsible for this thing?"
    n "Drawing, genuinely feeling guilty, slumps over, and zips the backpack up itself."
    dt "I'm so sorry..."
    n "..."
    n "..."
    n "..."
    n "Drawing thinks for a while."
    n "Despite its guilt, it feels as though it cannot be disrespected like that."
    dt "He threatened me.. It was probably a heat of the moment thing, but why? Have I really been a burden on him? I didn't feel like that at his home though.."
    n "From now on, Drawing is on higher alert around the boy."
    n "Drawing is conflicted on what to do next."
    n "Should it escape, because it is a burden? That way, it can leave the boy, and so the boy is no longer responsible for Drawing, and Drawing can gain some autonomy."
    n "Should it listen to the boy and stay? But the boy may prove to be hostile. Drawing doesn't want to put its life at stake. Perhaps it can just trust the boy? Who knows what others may think of Drawing, the boy seems like the only safe person for now."
    n "What will Drawing do?"
    label phase_2_temp_div_choice:
        menu:
            "MAKE A CHOICE:"
                
            "Unzip the backpack and leave the classroom.":
                n "Whatever choice you make, it is bound to have an impact. Choose wisely."
                menu:
                    n "ARE YOU SURE?"
                    "YES":
                        $ phase2_path = "leave"
                        n "Acceptable. Wise choice."
                        jump phase_2_part_2_leave
                    "NO":
                        jump phase_2_temp_div_choice
            
            "Stay curled up inside the backpack and wait.":
                n "Whatever choice you make, it is bound to have an impact. Choose wisely."
                menu:
                    n "ARE YOU SURE?"
                    "YES":
                        $ phase2_path = "stay"
                        n "Acceptable. Wise choice."
                        jump phase_2_part_2_stay
                    "NO":
                        jump phase_2_temp_div_choice
    
    # - PHASE 2 PART 2 (LEAVE) -
    label phase_2_part_2_leave:
    scene black
    with fade
    n "..."
    n "Drawing decides to leave."
    n "It slowly unzips the backpack, and carefully peeks out of the pocket."
    n "The classroom is eerily quiet and empty. Everyone has gone off to lunch."
    n "Drawing slowly slips out of the backpack, floating down onto the ground."
    dt "It seems as though the properties of physics apply to my body. At least I didn't feel any pain. I do wonder what pain feels like though."
    n "Drawing carefully unfolds itself, and stands up. The visible creases line its body."
    n "Drawing begins to walk towards the door, but not before zipping the boy's backpack up."
    n "A new sensation is felt, the hard plastic of the boy's backpack zipper touching Drawing's skin."
    $ touch_exposure += 1 # add large sparkles
    dt "Leave no trace behind..."
    n "Drawing quietly slides the classroom door open, listening for any sounds before peeking its head out."
    n "Fortunately, Drawing is already familiar with the sound of human voices, so it is able to realize that a few people are walking down the hallway. It is not yet safe to exit."
    n "Drawing peeks through the small window on the door and sees a few students walk by, talking amongst themselves."
    dt "... I wonder what it would be like to.. Nevermind. I need to focus on escaping."
    n "Once the coast is clear, Drawing listens for voices once more. Nothing. Drawing peeks out the door, looks both ways, and starts to carefully sprint in the opposite direction of the students who just walked by."
    n "Before Drawing turns the corner, it carefully scans for threats. Nothing unusual. Drawing proceeds as normal, making it to a stairwell that leads both upstairs and downstairs."
    n "Drawing is about to sprint upstairs, logically, as to make it to the school roof and then glide down to the ground, but its attention is suddenly grabbed by an attractive aura."
    dt "What is that? My nose is reacting..."
    n "Drawing's nose begins to quiver, searching for a scent it can not smell."
    $ smell_ecountered = True # add small sparkles
    n "Drawing's nose reacts once more."
    n "This time, a powerful aroma streams up Drawing's nose, startling it."
    n "Drawing's nose reacts vividly to the wondrous new scent."
    $ smell_exposure += 1 # add large sparkles
    dt "..What is this.. Delicious smell?!?"
    n "Drawing, captivated by the smell, can't help but follow the scent."
    n "Rushing down the stairs, Drawing stumbles upon the cafeteria, packed with hundreds of students."
    dt "Shoot! I have to get out of here!!"
    n "Before Drawing can sprint back up the stairs, the cafeteria door begins to open, and Drawing quickly leaps into the space under the stairs."
    n "The door swings open, and the voices echo in the stairwell."
    n "The echo of the door slamming open invigorates Drawing's ears."
    $ sound_exposure += 1 # add large sparkles
    n "Curled up, Drawing listens to the voices carefully."
    q "Dude, what was up with you know who earlier in class? I didn't expect him to sound so robotic."
    q "I don't know. Never really heard his voice before to be honest."
    q "C'mon, do you guys really think that's what he sounds like? I bet he just forgot to turn his phone off or something and Seeri picked up on the teacher's question."
    q "You're probably right. Either way though, let's just avoid that dude. Especially after what he did last year."
    n "The group of students walk up the stairs, their voices becomming muffled."
    n "Drawing, scanning the area, dashes up the stairs, up to the second floor, then the third, and finally making it to the rooftop."
    n "It pushes the heavy doors open, and a stream of light touches its face."
    n "It takes a second to register it, but it feels the warmth of the sun pressing on its 'skin'."
    n "Drawing's skin immediately reacts to the change in temperature."
    $ touch_exposure += 1 # add large sparkles
    n "Drawing, suddenly feeling this sensation, looks up to find the source. It blinks once. Nothing. It blinks again, and the sun smiles back at it, blinding its eyes."
    n "The intense rays of light cause Drawing to wince in response, closing its eyes momentarily."
    $ sight_exposure += 1 # add large sparkles
    n "With no time to lose, Drawing sprints towards the ledge of the roof, ready to float down below." # jump + air sound effect
    n "Without looking, Drawing jumps, the light air bringing him down to the surface below." # wind sound effect
    n "To everyone else, Drawing just looks like some random cardboard cutout falling from the sky."
    n "Nothing too suspicious.. Perhaps an art project someone made and hung on the school roof, captured by the wind."
    n "Drawing lands on the ground. It's warm and soft, similar to the recognizable texture of the boy's pillow. However, upon opening its eyes, Drawing sees green." # soft grass sound effect
    dt "Is this.. Grass?!?"
    n "The blades of grass tickle Drawing's face, but before Drawing can move and react, a stream of voices can be heard, and suddenly, Drawing's ears start to fill with noise."
    n "As drawing is lying there, the soft grass prickles Drawing's face, and it almost jerks up from the ticklish feeling."
    $ touch_exposure += 1 # add large sparkles
    n "Drawing realizes that it isn't alone, and freezes, trying not to move."
    q "Did that cutout just... Blink?!?"
    q "You're seeing things dude. If you think it's moving, it's probably the wind's doing."
    n "Voices among voices can be heard as several students gather around the courtyard."
    n "Then, a familiar voice rings in Drawing's ear."
    p "Drawing?! What are you.. Nevermind. Um, pretend to just be paper!"
    n "Drawing, hearing the voice of the boy, its creator, feels a rush of mixed feelings."
    n "Drawing doesn't want to listen to the boy, as he felt hurt from what happened earlier."
    n "But, at the same time, the logical choice is to listen, as Drawing doesn't know what's going on, and can't move its head around to observe, as it seems as though there are several eyes on it."
    n "Best to just stay still for the moment."
    n "The real question is, what's going on here?"
    jump phase_2_part_3

    # - PHASE 2 PART 2 (STAY) -
    label phase_2_part_2_stay:
    scene black
    with fade
    n "..."
    n "Drawing decides to stay."
    n "It's safer that way."
    n "Even if the boy is a little suspicious right now, listening to him might prove valuable, especially because Creator has already provided a place for Drawing to stay, and earning his trust now would be easier than earning a stranger's trust."
    n "Drawing sits in the backpack, curled up in a ball."
    n "After about 20 minutes of waiting, the sound of a door swinging open startles Drawing, but it covers its mouth before it makes any noise."
    $ sound_exposure += 1 # add large sparkles
    n "Footsteps rush towards the backpack as Drawing, more fearful than ever, clutches its jaw even tighter, trying not to let out a single sound."
    n "Suddenly, the backpack is zipped open, and a few folded up papers drop into the bag, falling on top of Drawing."
    n "The backpack is zipped up again, and then picked up by somebody."
    n "Drawing wants to confirm if it is the boy, but decides to not talk in case it isn't him."
    n "Either way though, the boy could have at least said it was him, though perhaps he was in a hurry."
    n "As the door opens and slams shut again, Drawing can hear that the person carrying the backpack away is running."
    n "Suddenly, a strange aura starts to suffocate Drawing, as it flows around in the cramped backpack."
    $ smell_encountered = True # add small sparkles
    n "The scent strikes up Drawing's nose, a strong, chemical smell."
    dt "This is paint, isn't it? I'm starting to feel a bit lightheaded..."
    $ smell_exposure += 1 # add large sparkles
    n "Drawing is confused where the smell is coming from, but is too drowsy to think straight."
    n "Drawing closes its eyes, as it drifts into the unconcious."
    n "..."
    n "..."
    n "..."
    n "Drawing awakens on a rough, patchy surface. As soon as it opens its eyes, it feels the warmth of the sun beaming on its 'skin', and the light piercing through its eyelids."
    $ touch_exposure += 1 # add large sparkles
    $ sight_exposure += 1 # add large sparkles
    n "Moving involuntarily, Drawing turns over on the ground, avoiding the harsh rays of the sun."
    n "A feeling similar to the boy's pillow caresses Drawing's hand."
    dt "Is this.. Grass..?"
    $ touch_exposure += 1 # add large sparkles
    dt "Where am I..."
    n "Suddenly, voices can be heard, and Drawing realizes it's not alone."
    q "I can't believe you're stealing art again! Be original for once. Last time it was portraits, now you have paintings and a paper cutout? This time I'm going to have to seriously contact administrators. I gave you a chance already, and you do it again..."
    n "The unfamiliar voice echoes throughout the courtyard, where many people have gathered."
    n "Then, a hand grabs Drawing by the waist, but is quickly intercepted by another hand, as Drawing is pulled towards a familiar voice."
    $ touch_exposure += 1 # add large sparkles
    p "Wait! I actually made this one! Take the rest, I don't care, but you won't take this one from me!"
    n "Drawing continues closing its eyes, confused but remains still."
    n "Stealing? Paintings? Another chance?"
    n "The real question is, what's going on here?"
    jump phase_2_part_3

    # - PHASE 2 PART 3 -
    label phase_2_part_3:
    scene black
    with fade
    n "..."
    n "The air is still. A deathly silence hangs in the air."
    n "Drawing, laying on the ground, tilts its head towards the sound of the loud noise echoing across the courtyard."
    q "Explain yourself! You can't keep getting away with this. I warned you once, and you have the audacity to do it again. I get that you're struggling, but that's no excuse for you to steal from others."
    n "Drawing glances over at the boy, who is on the ground, kneeling before a tall man, who Drawing assumes as an administrator, who is standing menacingly above him."
    n "The boy, trembling, manages a few words between his shaky breath."
    p "I-I'm sorry! I really mean it this time! Please, please don't punish me, I won't do it again, I swear- I swear on my tuition to this school, just please, anything but expulsion, I can't afford to go to any other school!"
    p "Look, it may seem like I'm stealing for malicious purposes, but I have a family to feed, my family doesn't make enough income to support ourselves, and I can't hold a stable job, I need the money I make from stealing these artworks!"
    p "I know it's not ok, but I'm really at a crossroads here... Please.. allow me to make up for my wrongdoings, I'll work hard to find a proper job, and I won't resort to theft!"
    n "For a moment, the administrators stern gaze relaxes."
    n "He says nothing, just standing there, looking down at the boy kneeling towards him as if he were a commoner bowing before a king."
    n "Then, the admin sighs, letting out a long, tired breath."
    a "Sit up. The proper punishment will be decided by the director. Whether that's suspension or expulsion, it doesn't matter."
    a "I get where you're coming from but stealing is never ok, and it is prohibited here. Of all places, stealing from an art school is like stealing fire from the gods."
    a "You're going to have a talk with the director, but first, you're going to return all of these artworks to their rightful owners, and apologize. For real this time, I know you just slipped them back into their canvases and desks last time."
    n "The admin continues to stare at the boy, seemingly expecting him to stand up now, with a look on his face that paints 'What are you waiting for?'"
    n "The boy, with a defeated, gaunt look on his face, slowly stands up, and starts to pick up the sprawled drawings on the ground, putting them into stacks on the grass, before picking up his backpack, ready to head back into the school to return the art properly."
    p "Drawing.. Come. Help me out, will you?"
    n "Drawing, surprised by his comment, hesitates."
    n "It hesitates because it's wary of trusting the boy, especially after what happened earlier, but not just that. There's a larger problem at hand."
    n "A few confused heads turn to look at the boy, then at Drawing."
    n "Voices erupt from the crowd, murmurs filling the space."
    q "Did he just.. Talk to that paper cutout?"
    q "Are you really surprised? He's probably crazy in the head."
    q "What the hell..."
    q "Guys, it's not like that thing is actually a living thing.."
    n "Drawing, despite deciding to reluctantly help the boy, stays still on the ground. It doesn't want to expose itself or put the boy at risk. Who knows how people might react if they realized there's a concious piece of paper out there?"
    p "Come on, I don't even care if people know you exist. Let's just.. Go."
    n "Drawing, making a decision, begins to get up."
    n "Until,"
    q "Stop right there. The decision has been made; you're getting expelled."
    n "The whole courtyard goes silent, and the previous commotion dies down within a second."
    n "Drawing glances at the boy, frozen in place. He slowly turns around, with a dreadful look on his pale face."
    p "Wait, wait, I thought we talked this through, I thought I was getting a second chance, what the hell is this about?!"
    n "Facing the boy, with arms crossed, a tired looking lady stares him right in the face."
    n "Drawing, confused, glances at the lady, then back at the boy, and back to the lady again."
    h "I'm the director of this school, and today, you're officially expelled." 
    h "There's nothing else to it. You know what you did wrong, and this is your punishment. Stealing once gets you a strict warning. Stealing twice calls for immediate action."
    h "The guidelines and code of conduct of this school state that stealing and plagiarism is a high class offense. Not only did you steal once, you stole twice, and ironically, you said the same apology last time, only to do it once more."
    h "We can't trust you. Pack your stuff and leave campus; do not come back. Leave the artwork there, I'll take care of that. I'll be contacting your parents later."
    n "The boy, taken aback, immediately shouts to defend himself."
    p "How was I supposed to know that was a high class offense? Who even reads the guidelines?! I can't afford any other school, you're just gonna leave me hanging like this? And, you know, giving me another chance then switching it up is absolutely outrageous."
    p "You know what.. I... I don't even care about this school anyway! Damn you all! I'm glad I don't have to ever come back to this school ever again!"
    n "The boy begins to storm off, his face scrunching up as his eyes begin to water." #stomping sounds
    n "Drawing can tell he didn't mean those words. For what empathy he has learned, the boy DOES want to be here. He wants to stay, and he wants to create. However, it doesn't seem like that will be happening anytime soon."
    h "Keep up that disrespect and no school will take you in. And I wasn't the one who gave you a second chance, that admin did, and he has no authority to do so. You were never guaranteed a second chance anyways. Have a good life."
    n "Drawing, trying its hardest not to move or react, suddenly feels as though it HAS to do something now. A gut feeling maybe? If it didn't act now, it would regret it later."
    n "But, what exactly is it supposed to do? The expulsion has already happened. The boy's footsteps are getting quieter. The director is beginning to turn around and walk away. Her voice ringing through the air as she demands all students return to class."
    n "The only thing Drawing can think of is to get up and expose itself to the world. There isn't much else it can do."
    n "With a new found resolve, Drawing decides to take it into its own hands. The hands that are beginning to fill with color, the ones that are beginning to feel for the first time."
    n "There's no going back now."
    n "Drawing stands up, and opens its mouth."
    d "We're not done yet!"
    n "Suddenly, everyone turns around, and their eyes fixate on Drawing."
    n "Some eyes go wide, some people scream."
    n "A rush of feelings drown out all of the noise, Drawing now given the spotlight."
    n "Drawing doesn't know what to say. Drawing all of this attention, for what reason?"
    n "It doesn't even know whether it will defend the boy, or leave him to deal with the consequences."
    n "There isn't a definitive choice, because both are logical and valid to Drawing."
    n "The scale weighs two choices. Defend the boy, accepting that humans are fundamentally flawed, but deserve the chance to change, for good this time, staying with the boy to help him grow as a person."
    n "Or, let the boy bear the consequences of his actions, deservingly so, cutting ties with him and prioritizing justice."
    n "Both choices are bound to have a major impact on both the boy and Drawing. There is no right or wrong answer."
    n "Shall he be punished for stealing fire, because stealing is a crime, or shall he be pardoned for gifting fire to humanity, because gifting is charity?"
    n "Leaving will ultimately allow Drawing to gain self autonomy, and staying will ultimately allow Drawing to gain a grasp into the human soul."
    n "Choose wisely."
    n "The world is your oyster."
    label phase_3_perm_div_choice:
        menu:
            "WHAT WILL DRAWING DO?:"
                
            "Defend the boy":
                n "Whatever choice you make, it WILL have an impact. Choose wisely."
                menu:
                    n "ARE YOU SURE?"
                    "YES":
                        $ defended_creator = True
                        n "Wise choice. May your wisdom blossom the years that follow. The destiny of the flame carried by the champion has been set in stone."
                        jump phase_3_path_a_start
                    "NO":
                        jump phase_3_perm_div_choice
            
            "Turn him in":
                n "Whatever choice you make, it WILL have an impact. Choose wisely."
                menu:
                    n "ARE YOU SURE?"
                    "YES":
                        $ defended_creator = False
                        n "Wise choice. May your wisdom blossom the years that follow. The destiny of the flame carried by the champion has been set in stone."
                        jump phase_3_part_b_start
                    "NO":
                        jump phase_3_perm_div_choice
    
    # - PHASE 3 PATH A -
    label phase_3_path_a_start:
    scene black
    with fade
    n "The flame the boy carries has been rekindled."
    n "He shall be pardoned, because gifting fire is charity."
    n "Drawing, standing in the middle of the courtyard, with dozens of eyes on it, begins to speak, feeling at ease now that it has made its decision."
    d "Everyone, I'll spare you the details of who I am or what I am, but please, listen to what I have to say."
    n "The silence of the courtyard is deafening, the light breeze of the afternoon whistles in the air, as Drawing begins to speak again."
    d "This boy right here, whatever you may think of him; a student, a nobody, or a thief, he's the one who created me."
    d "MY creator."
    d "..."
    d "I acknowledge what he has done wrong, and frankly, I can't condone what he has done, but that doesn't mean I can't forgive him."
    d "Now, I'm not saying this just to pay him back for creating me, and you guys probably don't even understand what I am."
    d "I don't as well."
    d "But, the fact of the matter is, I was not plagiarized, I am a one of a kind, original piece of artwork."
    d "I want all of you to know, despite what he has done, despite everything, he is still human. Please, treat him as so."
    d "..."
    d "What I'm really saying here, is that I believe he deserves a third, and final chance."
    d "..."
    d "I know he has made some poor decisions, broke promises, and is untrustworthy, but if you're willing to give him one final chance..."
    d "We can really help him achieve his full potential, and set him on the right path."
    d "For good this time."
    d "Please. He's clearly struggling, and needs help."
    n "Near the gate of the school, the boy has his back towards Drawing."
    n "For a split second, the tight grip of his fist loosens."
    n "From the side of the school, students, teachers, admins, and the director stand in awe as they stare at Drawing."
    n "Drawing, seemingly satisfied, smiles."
    n "The tips of his fingers glow as bright as ever, the color now seeping into his palms and wrists."
    d "I don't need an answer right now."
    d "Even if you do go through with the expulsion, there's no animosity."
    d "I hope you'll take my words into consideration."
    n "And with that, Drawing turns around, and begins to walk towards the boy, one stride at a time."
    n "Drawing, reflecting on what it said, begins to grasp the core idea of humanity."
    n "What does it mean to be human?"
    n "Why, it is the connections we make that make us human."
    n "The human connection that fills our world with color."
    n "..."
    n "..."
    n "..."
    d "Let's go home, shall we?"
    n "The lonesome boy turns his head around, his hands shaking and his lips quivering."
    n "A croaky but earnest voice escapes his lips, tears rolling down his eyes, catching the reflection of the sun."
    p "Yeah."
    p "Let's go home."
    n "Drawing and the boy walk out the school gates and don't turn back."
    n "In no rush, they walk home silently."
    n "They stop as cars drive by, and walk across when it's safe to go."
    n "The quiet 'tap', 'tap', 'tap' of the boy's shoes as they walk on the sidewalk, the crumpling paper sound of Drawing's paper pressing against the concrete."
    n "All the little details, Drawing begins to appreciate."
    n "It doesn't have much to say, and neither does the boy."
    n "They just walk, as if they had been friends for so long."
    n "Drawing looks over at the boy."
    n "His tears had dried up, but the visible streaks were still smeared on his face."
    n "It reminded Drawing a lot of the color that had begun to fill it, both physically and metaphorically."
    n "They walk in silence."
    n "..."
    n "..."
    n "..."
    p "Thank you."
    d "For what?"
    p "Nevermind."
    p "Can we talk?"
    d "Sure."
    n "..."
    p "You know I was stealing artwork, right?"
    d "Of course."
    p "And I was making money off of it, and claiming it as my own."
    d "You were doing so for a reason. It wasn't malicious."
    p "..."
    p "My family isn't exactly well off."
    d "I know."
    d "But I can help."
    p "..."
    p "How though..."
    d "I don't know yet, but we'll find a way. A safer way."
    d "Even if you don't know where you are going, whichever way you go, you end up somewhere different from where you started."
    p "What if you walk on a path that loops back to where you started?"
    d "Then you haven't moved on."
    p "Then how do I move on?"
    d "You find a new path."
    p "But what if there isn't another path?"
    d "Then you create your own."
    p "..."
    p "I'm still not sure what to do next."
    p "I need to find a new way to support my family. A safer way."
    d "It's okay to not know yet."
    d "I'll be right here, guiding you along the way."
    d "I promise, I'll help you in any way I can."
    p "..."
    p "Why?"
    d "Because you're my friend, of course."
    d "That's just what friends do."
    n "The boy is silent, he keeps walking."
    p "How long have we been friends? Just now?"
    d "No. Since the very beginning."
    d "You're the one who gave me the light of life."
    d "And now it's my turn to brighten yours."
    n "They continue to walk in silence."
    n "Drawing turns over to look at the boy."
    n "A small smile is drawn across the boy's face."
    n "They make it to a crossroads, as the road splits in two."
    p "Both ways lead home."
    d "So, which way should we go?"
    p "..."
    p "Neither. Let's take the shortcut. Over the hill!"
    d "Wait, what? Hey!"
    n "The boy begins to sprint up the hill."
    n "He falls, but he gets back up again, smiling."
    p "[player_name]!"
    p "What are you waiting for? Come on!"
    n "Drawing begins to say something, but just smiles."
    n "It knows what this is."
    n "A new path forward."
    n "The sky is painted with many vibrant colors, the pinks and oranges and reds and yellows of the sunset."
    n "There's a little more color in Drawing's life."
    n "Drawing begins to run towards the hill."
    n "Each new step, it's being..."
    n "Colored."                  

    return

    # - PHASE 3 PATH B -
    label phase_3_path_b_start:
    scene black
    with fade
    n "The flame the boy carries has been put out."
    n "He shall be punished, because stealing is a crime."
    n "Drawing continues to stand there, in the middle of the courtyard."
    n "Given the spotlight, it seems as though it is about to say something."
    n "But, as it is about to speak, it closes its mouth, and chooses not to."
    n "Why?"
    n "Why, he has chosen to allow the expulsion to follow through."
    n "There isn't much to it, this is just karma."
    n "The boy shouldn't have stolen, and that's that."
    n "In the distance, the boy walks out of the school gates, giving no glance over to Drawing whatsoever."
    n "Their paths have split, it seems, fate."
    n "Stunned, the audience speaks amongst themselves, confused as to what just happened."
    n "More importantly, they are skeptical of this suddenly walking, talking piece of paper."
    h "W-what are you? Who are you?"
    n "Drawing, still staring at the school gate, turns around."
    d "I am my own person. Please excuse me."
    n "And with that, Drawing coolly walks towards the school gate, making his departure."
    n "Still stunned, the director seems to want to say something, but lets Drawing go."
    n "..."
    n "..."
    n "..."
    n "Drawing, standing in front of the school gate now, turns back once more."
    n "The audience is still staring back at it, in silence."
    n "Whether it was out of curiosity, out of fear, Drawing did not know."
    n "However, Drawing keeps walking."
    n "For it is its own person, no matter what others think."
    n "Now that it is own its own, it must learn the grasps of human life."
    n "Perhaps Drawing will attend school? Or get a job?"
    n "No. Drawing does not need to go to school. It knows enough."
    n "However, to get a decent paying job, it may need some credentials, such as a college degree."
    dt "I'll think about it later. What matters most is what I do right now."
    n "There's a few ideas as to what Drawing might want to do now."
    n "It could pursue justice, gather more evidence to send the boy's case to court."
    n "Well, it's already cut ties with the boy."
    n "There's no point in adding fuel to the fire."
    n "The proper punishment, expulsion, as already been set in place."
    n "To Drawing, independence means moving on and living on your own terms."
    n "Not getting revenge or pursuing blind justice for something that never even affected it directly in the first place."
    n "So what if the boy got in trouble for stealing artwork, that is none of Drawing's business."
    n "It isn't its obligation to go back and make amends, nor go back and make things worse."
    n "Life goes on, there is no point in walking the same path twice, it must forge its own path here and now."
    n "The boy may have given it life, but there is no obligation for any repayment, when it isn't even in debt."
    n "Especially after how the boy has treated it."
    n "But, as these thoughts flowed through Drawing's stream of conciousness,"
    n "It decides to just move on."
    n "Letting the waves carry it to its destination, as it sails across the sea on its own."
    n "It's own path."
    n "..."
    n "..."
    n "..."
    qt "I am content."
    qt "I hold a job as a writer for the daily newspaper, documenting the happenings in the city."
    qt "How i got this job, it's complicated."
    qt "Being non-human in a human society is tough, but after a long time, I was able to find stable footing."
    qt "One day, I was offered to cover the story of a student who was expelled for stealing and plagiarizing artwork from his school,"
    qt "Now a college student working to repay his debt, the debt he incurred by selling those artworks."
    qt "Seems as though the clients want their money back."
    qt "This is none of my business."
    qt "And so, I politely declined."
    qt "He got what was coming for him."
    qt "I can't help but feel a bit bad for him, but a crime is a crime."
    qt "He should be able to find some steady ground after college anyways."
    qt "If I can do it, he can too."
    qt "Do I plan to meet up with him again?"
    qt "No."
    qt "I've already moved on."
    qt "I am merely an observer, for people of all walks of life who I cover in my writings."
    qt "Although I didn't write about him, I'm still sharing my thoughts about him here."
    qt "Haha, how ironic."
    qt "I said I moved on but I still think about him sometimes."
    qt "Either way, I'm happy with where I am now."
    qt "I'm my own person now, and despite outward appearances, I'm as human as ever."
    qt "I don't need to have my hand held for everything."
    qt "I've basically figured everything out own my own."
    qt "I have a job, I rent an apartment, I cook my own food."
    qt "Well, I have to be extra careful when cooking, I'm just paper after all."
    qt "I got to experience many things for myself, like my first time on a plane, or my first time eating spicy food."
    qt "The little things, they stick with you for a while, you know?"
    qt "I guess that's just a part of being human."
    qt "I learned that life isn't just confined to the things I once knew."
    qt "Outside the small neighborhood the boy lived in, there's so much to explore and learn."
    qt "I never realized how colorful the world is, but I guess now that I'm on my own, I have to evaluate my own surroundings."
    qt "It makes sense that I only just now picked up on it."
    qt "Being on my own is tough."
    qt "But hey, is hardship not what builds character?"
    qt "I'm looking forward to whatever life throws at me next."
    qt "Today, I received my first paycheck."
    qt "I went out to the store, and bought something kind of useless."
    qt "This is what capital is for, no?"
    qt "The splendid things in life, the ones that bring you joy, even if they are quite redundant."
    qt "I bought a colorful pillow."
    qt "Full circle, huh?"
    qt "Nah. It's square."
    qt "With each new thing I do on my own, there's a little more color in my life."
    qt "Whether its buying my own things, or cooking my own food,"
    qt "My life is a bit more..."
    qt "Colored."
    qt "Talk to you soon, \n[player_name]."

    return