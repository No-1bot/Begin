import time
import sys
import random


def slow_text(text, delay=0.04):  # Adjusted delay for slightly slower typing to make an eerie feeling
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


class Player:
    def __init__(self, name):
        self.name = name
        self.artifacts = []
        self.has_healing_potion = False
        self.has_magic_cloak = False
        self.sanity = 100  # A stat to make the game absurdly hard for no reason. Am just a sadist

    def lose_sanity(self, amount):
        self.sanity -= amount
        slow_text(f"Your sanity slips. Current Sanity: {self.sanity}/100")
        if self.sanity <= 0:
            slow_text(
                "The horrors of this place have shattered your mind. You collapse, a broken husk.")
            end_game("insanity")

    def gain_sanity(self, amount):
        self.sanity += amount
        if self.sanity > 100:
            self.sanity = 100
        slow_text(
            f"You feel a moment of clarity. Current Sanity: {self.sanity}/100")

    def add_artifact(self, artifact):
        self.artifacts.append(artifact)
        slow_text(f"You acquired the **{artifact}**!")

    def remove_random_artifact(self):
        if self.artifacts:
            lost_artifact = random.choice(self.artifacts)
            self.artifacts.remove(lost_artifact)
            slow_text(
                f"A chilling whisper steals one of your possessions... you lost the **{lost_artifact}**!")
            return True
        return False

    def has_all_artifacts(self):
        return "Gem of Insight" in self.artifacts and "Emerald Fang" in self.artifacts and "Obsidian Eye" in self.artifacts


def end_game(reason):
    if reason == "insanity":
        slow_text("\n*** GAME OVER: Lost to the Abyss Within ***")
    elif reason == "death":
        slow_text("\n*** GAME OVER: Your Life Force Drained Away ***")
    elif reason == "escape":
        slow_text("\n*** CONGRATULATIONS! You've Escaped This Nightmare! ***")
    elif reason == "cursed_death":
        slow_text("\n*** GAME OVER: The Cursed Forest Claimed Another Soul ***")
    elif reason == "drowning":
        slow_text("\n*** GAME OVER: Drowned in the Depths of Despair ***")
    elif reason == "riddle_failure":
        slow_text(
            "\n*** GAME OVER: Your Mind Failed, and the Darkness Consumed You ***")
    sys.exit()


def start_game():
    print("Before we begin, what is your name Adventurer?:> ")
    player_name = input()
    player = Player(player_name)
    slow_text(
        f"Welcome Adventurer **{player.name}** to Saleem's Weird Game. May your sanity endure.")
    slow_text("\nYou find yourself in a dark room with nothing but an eerie message plastered on all the walls: 'Get the fuck out'. The air is thick with unseen dread. Your sanity feels fragile, hanging by a thread.")
    slow_text("You see two doors. One, an unsettling **blue**, is to your right. The other, a pulsating **red**, is to your left. Which door do you choose?")

    while True:
        x = input("Left or Right: ").lower()
        if x == "left":
            room_2(player)
            break
        elif x == "right":
            room_3(player)
            break
        else:
            slow_text(
                "The doors mock your indecision. Choose wisely, or remain trapped in this limbo. Left or Right?")

#    Rooms


def room_1(player):  # Empty room since its the starting room
    slow_text("\nYou're back in the initial, oppressive dark room. The 'Get the fuck out' message seems to leer at you more intently now. Your mind reels, a ghost of a memory from where you came...")
    slow_text("Two doors beckon: **Blue** to your right, **Red** to your left.")
    player.lose_sanity(5)  # Sanity drain for being back here coz u stupid

    while True:
        x = input("Left or Right: ").lower()
        if x == "left":
            room_2(player)
            break
        elif x == "right":
            room_3(player)
            break
        else:
            slow_text(
                "Hesitation is a luxury you cannot afford here. Left or Right?")


def room_2(player):  # Trap room - lose 1 artifact if you have one, or sanity most likely sanity coz am losing mine
    slow_text("\nThe **Red Door** groans open, revealing a chamber filled with rusted spikes and a chilling, metallic scent. This is the **'Spiked Gauntlet of Regret'**.")
    slow_text("A pressure plate clicks beneath your foot. You're caught!")
    player.lose_sanity(10)

    if player.remove_random_artifact():
        slow_text("You feel a phantom limb being torn away as a sharp pain lances through you. A treasured item vanishes into the void.")
    else:
        slow_text("With no artifact to sacrifice, the spikes scrape against your very soul, draining your will. Your sanity plummets further.")
        player.lose_sanity(20)

    slow_text(
        "Two exits: a crumbling archway to your left, and a shadowy passage to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            slow_text("You stumble back through the crumbling archway...")
            room_1(player)  # Goes back to start but why though?
            break
        elif choice == "right":
            slow_text(
                "You push through the shadowy passage, the dread clinging to you.")
            room_5(player)
            break
        else:
            slow_text(
                "The spiked walls seem to close in. Choose, NOW. Left or Right?")


def room_3(player):  # Treasure: Minor healing potion i say minor but it's OP
    slow_text("\nThe **Blue Door** leads to a strangely serene, yet unnerving, room. Moonlight filters through a cracked ceiling, illuminating a single, shimmering vial on a pedestal.")
    slow_text(
        "This is the **'Sanctuary of Fleeting Hope'**. You find a **Minor Healing Potion**.")
    player.has_healing_potion = True
    player.gain_sanity(15)

    slow_text(
        "Two more doors: an ivy-covered one to your left, and a perpetually dripping one to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_6(player)
            break
        elif choice == "right":
            room_4(player)
            break
        else:
            slow_text(
                "The stillness here is unnerving. Make a choice. Left or Right?")


def room_4(player):
    slow_text("\nThe dripping door reveals a narrow, waterlogged corridor leading to a cavern. The air is thick with the scent of damp earth and something ancient. This is the **'Grotto of Whispers'**.")
    slow_text("Deep within a crystalline fissure, you spot a pulsating, emerald-green stone. It hums with a faint, otherworldly energy. This is the **'Gem of Insight'**.")
    player.add_artifact("Gem of Insight")
    player.gain_sanity(5)  # get sanity coz i pity them

    slow_text("Two paths diverge: a narrow crevice to your left, and a swirling, mist-filled archway to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_7(player)
            break
        elif choice == "right":
            mystery_room_a(player)
            break
        else:
            slow_text(
                "The mist seems to thicken with your hesitation. Left or Right?")


def room_5(player):
    slow_text("\nThe shadowy passage deposits you into a disorienting space. The walls shift and ripple, and your sense of direction utterly fails. This is the **'Labyrinth of Lost Directions'**.")
    slow_text("You feel a sudden, jarring pull... you are being warped!")
    player.lose_sanity(10)  # The disorientation is mentally combombulating

    warp_destination = random.choice([room_3, room_8])
    warp_destination(player)


def room_6(player):
    slow_text("\nThe ivy-covered door creaks open to reveal a room filled with strange, glowing spores. The air here feels heavy, almost sentient. This is the **'Spore Chamber of Forgetting'**.")
    slow_text(
        "The spores begin to fill your lungs, stealing your memories, your very sense of self.")

    if player.has_healing_potion:
        slow_text("Instinctively, you uncork the Minor Healing Potion and gulp it down. The liquid burns, then clears your mind. The spores' effects are mitigated!")
        player.has_healing_potion = False
        slow_text(
            "You feel an oppressive force trying to pull you back, but you resist.")
        slow_text("Two new passages appear: one shrouded in thick cobwebs to your left, and another, strangely inviting, to your right.")
        while True:
            choice = input("Left or Right: ").lower()
            if choice == "left":
                room_8(player)
                break
            elif choice == "right":
                room_9(player)
                break
            else:
                slow_text(
                    "The spores are still in the air. Decide, quickly! Left or Right?")
    else:
        slow_text("Without a countermeasure, the spores overwhelm you. Your mind goes blank, and you feel yourself dragged away, back to the beginning of this hell.")
        player.lose_sanity(25)
        room_1(player)  # Warp to Start coz i wnaat them to suffer


def room_7(player):  # Treasure: Gold - useless except as a distraction to the player of course
    slow_text("\nThe narrow crevice leads to a glistening cavern. Gold nuggets litter the ground, shimmering in the dim light. This is the **'Glittering Deception'**.")
    slow_text(
        "You gather a handful of the glistening gold. It feels heavy, cold, and utterly useless here.")

    player.lose_sanity(5)

    slow_text(
        "Two openings: one a dark, foreboding tunnel to your left, the other a gaping maw to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_10(player)
            break
        elif choice == "right":
            slow_text(
                "You venture into the gaping maw, a sense of unease growing...")
            # This was calling an undefined function, had to ask a professional. Now it directly handles artifact loss
            slow_text("As you step through the maw, the floor gives way! You tumble into a chamber of jagged rocks. This is the **'Chamber of Unburdening'**.")
            player.lose_sanity(15)
            if player.remove_random_artifact():
                slow_text(
                    "One of your precious artifacts slips from your grasp, swallowed by the treacherous depths. The sense of loss is profound.")
            else:
                slow_text(
                    "You have nothing to lose but your mind. The fall rattles your very being, and your sanity takes a severe blow.")
                player.lose_sanity(25)
            # After the trap, where do they go? Doom.
            slow_text("You crawl out of the pit, bruised and shaken. A single, ominous door stands before you. This door will lead you into the cursed forest.")
            while True:
                choice = input("Enter the Cursed Forest? (yes/no): ").lower()
                if choice == "yes":
                    cursed_forest_encounter(player)
                    break
                elif choice == "no":
                    slow_text(
                        "You refuse to enter. The darkness of the chamber begins to close in around you, a silent, suffocating embrace.")
                    slow_text(
                        "You curl into a ball, succumbing to the overwhelming despair. This is your end.")
                    end_game("death")
                else:
                    slow_text(
                        "The door seems to pulse, urging your decision. Yes or No?")
            break
        else:
            slow_text("The gold glints mockingly. Choose a path. Left or Right?")


def mystery_room_a(player):
    # The logic for this room was pure guessing and prayers.
    slow_text("\nAs you step through the swirling, mist-filled archway, the floor gives way! You tumble into a chamber of jagged rocks. This is the **'Chamber of Unburdening'**.")
    player.lose_sanity(15)

    if player.remove_random_artifact():
        slow_text("One of your precious artifacts slips from your grasp, swallowed by the treacherous depths. The sense of loss is profound.")
    else:
        slow_text(
            "You have nothing to lose but your mind. The fall rattles your very being, and your sanity takes a severe blow.")
        player.lose_sanity(25)

    slow_text(
        "You crawl out of the pit, bruised and shaken. A single, ominous door stands before you. This door will lead you into the cursed forest.")
    while True:
        choice = input("Enter the Cursed Forest? (yes/no): ").lower()
        if choice == "yes":
            cursed_forest_encounter(player)
            break
        elif choice == "no":
            slow_text(
                "You refuse to enter. The darkness of the chamber begins to close in around you, a silent, suffocating embrace.")
            slow_text(
                "You curl into a ball, succumbing to the overwhelming despair. This is your end.")
            end_game("death")
        else:
            slow_text("The door seems to pulse, urging your decision. Yes or No?")


def room_8(player):
    slow_text("\nBeyond the cobwebbed passage lies a crypt filled with an unnatural cold. Spectral figures flit just beyond your vision. This is the **'Crypt of Whispering Souls'**.")
    slow_text("Amongst the skeletal remains, an ancient, emerald-hued tusk gleams. It radiates malevolent power, yet you feel compelled to take it. This is the **'Emerald Fang'**.")
    player.add_artifact("Emerald Fang")
    player.lose_sanity(5)

    slow_text("Two paths beckon: a gaping maw resembling a dragon's mouth to your left, and a shimmering portal to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_11(player)
            break
        elif choice == "right":
            mystery_room_c(player)
            break
        else:
            slow_text("The whispers grow louder. Choose. Left or Right?")


def room_9(player):
    slow_text("\nAhead lies a chamber with walls inscribed with arcane symbols. In the center, a pedestal holds a single, glowing orb. This is the **'Chamber of Enigmas'**.")
    slow_text("The orb pulses, and a disembodied voice echoes: 'I have cities, but no houses; forests, but no trees; and water, but no fish. What am I?'")
    player.lose_sanity(10)

    riddle_attempts = 3
    while riddle_attempts > 0:
        answer = input("Your answer: ").lower()
        if answer == "a map":
            slow_text(
                "The orb glows brighter, and the symbols on the walls align. A new passage materializes!")
            slow_text(
                "Two paths: a solid stone archway to your left, and a shimmering distortion to your right.")
            while True:
                choice = input("Left or Right: ").lower()
                if choice == "left":
                    room_12(player)
                    break
                elif choice == "right":
                    room_4(player)
                    break
                else:
                    slow_text(
                        "The newly formed paths seem to waver. Choose wisely. Left or Right?")
            break  # Exit riddle loop i doubt it though
        else:
            riddle_attempts -= 1
            if riddle_attempts > 0:
                slow_text(
                    f"The voice sneers, 'Incorrect. You have {riddle_attempts} attempts remaining before your mind unravels.'")
                player.lose_sanity(10)
            else:
                slow_text(
                    "The orb pulsates wildly, then explodes in a burst of dark energy! Your mind is shattered by the force of your failure.")
                end_game("riddle_failure")


def room_10(player):
    slow_text("\nThe dark tunnel opens into a vast, empty cavern. The air is stagnant, and the silence is deafening. This is the **'Void of Despair'**.")
    slow_text(
        "There is nothing here. Only the crushing weight of emptiness. You feel your hope draining away.")
    player.lose_sanity(15)

    slow_text("Two ways forward: a cramped crawlspace to your left, and a chasm that seems to stretch into nothingness to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_13(player)
            break
        elif choice == "right":
            slow_text("You leap into the chasm, the void calling to you. The fall is endless, and you find yourself back where it all began, your memory of the journey a fractured nightmare.")
            player.lose_sanity(20)
            room_1(player)
            break
        else:
            slow_text("The emptiness is suffocating. Left or Right?")


def room_11(player):
    slow_text("\nThe dragon's maw-like opening leads to a treasury, but it's not gold that gleams here. A cloak woven from shadows shimmers on a forgotten altar. This is the **'Vestibule of Illusions'**.")
    slow_text("You claim the **Magic Cloak**. It feels impossibly light, yet seems to absorb the surrounding gloom.")
    player.has_magic_cloak = True
    player.gain_sanity(10)

    slow_text(
        "Two passages: one leading deeper into the dark to your left, and a swirling vortex to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_14(player)
            break
        elif choice == "right":
            slow_text(
                "You step into the swirling vortex, and your world spins...")
            room_5(player)
            break
        else:
            slow_text(
                "The cloak seems to whisper its protection. Choose a path. Left or Right?")


def room_12(player):
    slow_text("\nThe solid stone archway leads to a chamber of disturbing carvings. At its center, a single, unblinking eye carved from polished obsidian rests on a blood-stained plinth. This is the **'Sanctum of Primal Visions'**.")
    slow_text("You feel a profound sense of unease as you take the **'Obsidian Eye'**. It feels as though it's watching you, delving into your deepest fears.")
    player.add_artifact("Obsidian Eye")
    player.lose_sanity(15)

    slow_text(
        "Two exits: a rough-hewn tunnel to your left, and a strangely familiar passage to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_15(player)
            break
        elif choice == "right":
            room_11(player)  # Back to Room 11 pls
            break
        else:
            slow_text(
                "The eye seems to bore into your soul. Decide. Left or Right?")


def room_13(player):  # Trap Room - lose cloak if u have it, or artifact/sanity if no cloak
    slow_text("\nThe cramped crawlspace opens into a suffocating chamber. The air is thick with dust and the scent of decay. Spikes jut from the ceiling, threatening to descend. This is the **'Crushing Chamber'**.")
    slow_text("The ceiling begins to lower, slowly, inexorably.")
    player.lose_sanity(10)

    if player.has_magic_cloak:
        slow_text("The Magic Cloak flares with dark energy, creating a momentary shield around you! The spikes scrape against it, but you are spared. The cloak, however, is torn and useless.")
        player.has_magic_cloak = False
    else:
        slow_text("With nothing to protect you, the crushing pressure causes a searing pain. You manage to escape, but something essential is ripped from your grasp.")
        if player.remove_random_artifact():
            slow_text("You lost an artifact to the crushing walls!")
        else:
            slow_text(
                "You have nothing left to give but your sanity. The trauma of the near-crushing blow shatters your composure.")
            player.lose_sanity(30)

    slow_text(
        "Two escape routes: a narrow crevice to your left, and a shimmering distortion to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_14(player)
            break
        elif choice == "right":
            slow_text("You stumble through the distortion, the world spinning...")
            room_6(player)
            break
        else:
            slow_text(
                "The ceiling groans, threatening to collapse. Choose! Left or Right?")


def room_14(player):
    slow_text("\nThe narrow crevice leads to a room where shadows dance on their own. Whispers fill the air, insidious and unsettling. This is the **'Hall of Whispering Fates'**.")
    player.lose_sanity(10)

    outcome = random.choice(["lose_artifact", "get_clue", "nothing"])

    if outcome == "lose_artifact":
        slow_text(
            "A disembodied hand seems to reach out from the shadows, snatching something from your pouch!")
        if player.remove_random_artifact():
            slow_text(
                "You feel a profound sense of loss as another artifact vanishes.")
        else:
            slow_text(
                "There's nothing left to take but your mind. The violation leaves you reeling.")
            player.lose_sanity(20)
    elif outcome == "get_clue":
        slow_text("Amidst the cacophony of whispers, one voice becomes clear, chillingly precise: 'The final gate demands what was lost, then reclaimed, then seen. Seek the three eyes of the abyss.'")
        slow_text("It's a cryptic clue, but it stirs a spark of hope... and fear.")
    else:
        slow_text(
            "The whispers torment you, but nothing tangible happens. Yet, the ordeal leaves you feeling drained.")

    slow_text(
        "Two more doors: a strangely plain one to your left, and a pulsating one to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_15(player)
            break
        elif choice == "right":
            room_9(player)  # Back to Room 9 (Puzzle Room) i should probably rethink this
            break
        else:
            slow_text("The whispers mock your hesitation. Left or Right?")


def room_15(player):  # Final Puzzle Gate - needs the 3 artifacts to pass
    slow_text("\nThe plain door reveals a colossal, obsidian gate, etched with ancient, unholy symbols. Three empty sockets mar its surface. This is the **'Gate of the Threefold Seal'**.")
    slow_text("A resonant voice booms from the gate itself: 'To pass, you must present the three eyes of the abyss: The Gem of Insight, The Emerald Fang, and The Obsidian Eye.'")
    player.lose_sanity(15)  # just coz i hope u lose when u see it

    if player.has_all_artifacts():
        slow_text("You carefully place the **Gem of Insight**, the **Emerald Fang**, and the **Obsidian Eye** into their respective sockets.")
        slow_text("The gate shudders, then grinds open with a sound that scrapes at your very soul. Beyond lies a blinding white light.")
        slow_text(
            "Two final choices: step into the searing light to your left, or flee back into the darkness to your right.")
        while True:
            choice = input("Left or Right: ").lower()
            if choice == "left":
                slow_text("You step into the light. It's overwhelming, cleansing, and utterly terrifying. You feel yourself pulled away from this nightmare, emerging into... something else.")
                end_game("escape")
                break
            elif choice == "right":
                slow_text("The light is too much. You recoil, fleeing back into the oppressive darkness of the preceding room. The gate slams shut behind you with a deafening thud.")
                slow_text(
                    "You've chosen to remain in this cursed labyrinth. The horrors await your return.")
                room_8(player)
                break
            else:
                slow_text(
                    "The light pulsates, urging your decision. Left or Right?")
    else:
        slow_text("The gate remains sealed. 'You lack what is required, mortal. Return when you have found the true essence of the abyss. Or perish trying.'")
        slow_text(
            "The gate's presence radiates intense despair. You feel a pull towards the darkness behind you.")
        slow_text("Two paths remain: retreat into the familiar darkness to your right, or attempt to force the gate, a futile endeavor to your left.")
        while True:
            choice = input("Left or Right: ").lower()
            if choice == "left":
                slow_text(
                    "You desperately try to force the massive gate. It's immovable. The effort, and the realization of your failure, breaks something within you.")
                player.lose_sanity(40)  # Huge sanity loss for a useless attempt
                end_game("insanity")
                break
            elif choice == "right":
                slow_text(
                    "You turn your back on the impossible gate, retreating into the cold, familiar passages.")
                room_8(player)
                break
            else:
                slow_text("The gate mocks your indecision. Left or Right?")

#   Cursed Forest Integration


def cursed_forest_encounter(player):
    slow_text(
        "\nYou have entered the domain of Death, the **'Cursed Forest of Merrywood'**.")
    slow_text("You can feel the forest draining your vitality, your very essence. The trees twist into grotesque shapes, their branches like skeletal fingers reaching for you. Your sanity is constantly under siege here.")
    player.lose_sanity(15)  # lose sanity coz why not
    slow_text("Fear swells up from within you. You begin running aimlessly and come across two paths. One has a faint river stream beside it, the other has weird, guttural noises that give you goosebumps and make your skin crawl.")
    slow_text(
        "Which path will you go towards? \n  a = towards the stream    b = towards the noise")

    while True:
        y = input("a or b: ").lower()
        if y == "a":
            slow_text("You come across a river. The water is black and still, reflecting the twisted trees like a broken mirror. It looks deep, and unnervingly silent.")
            player.lose_sanity(10)  # At this point u already lost ngl
            slow_text("Do you attempt to cross the river, or follow its edge?")
            cross_choice = input("Cross or Follow: ").lower()
            if cross_choice == "cross":
                slow_text(
                    "You wade into the black water. It's impossibly cold, and thick with an unseen current. Your feet sink into the muddy bottom, pulling you down...")
                slow_text(
                    "The river's icy grip tightens. You struggle, but the cold seeps into your bones, and the darkness consumes you.")
                end_game("drowning")
            elif cross_choice == "follow":
                slow_text(
                    "You follow the river's edge, hoping it leads somewhere less dreadful. The path is treacherous, and the air grows heavier with each step.")
                slow_text(
                    "After what feels like an eternity, the river empties into a hidden grotto. You see a glimmer of something familiar...")
                room_4(player)
            else:
                slow_text(
                    "The river murmurs, an invitation to despair. Cross or Follow?")
            break
        elif y == "b":
            slow_text("You head towards the unsettling noises. They grow louder, a cacophony of guttural growls and wet, tearing sounds. The trees close in around you, forming a suffocating tunnel.")
            player.lose_sanity(20)
            slow_text("You stumble upon a clearing. Before you stands a grotesque creature, feasting on what appears to be a dismembered deer. Its eyes glow with malevolent hunger. It turns its head slowly towards you.")
            slow_text(
                "Do you try to **fight** the creature, or **flee** back into the dense undergrowth?")
            action_choice = input("Fight or Flee: ").lower()
            if action_choice == "fight":
                slow_text("You raise your fists (or whatever pathetic weapon you have) against the monstrous entity. It merely grins, revealing rows of needle-sharp teeth. The fight is over before it truly begins.")
                slow_text(
                    "The creature lunges, and the last thing you hear is the wet tearing sound you've grown to dread.")
                end_game("cursed_death")
            elif action_choice == "flee":
                slow_text("You turn and run, blindly crashing through the thorny bushes. The creature's roars echo behind you, but you don't look back. You run until your lungs burn and your legs give out.")
                slow_text(
                    "You collapse, gasping for air. When you look up, the dense forest has given way to... something else. A flicker of hope amidst the dread.")
                room_8(player)
            else:
                slow_text("The creature twitches, impatient. Fight or Flee?")
            break
        else:
            slow_text("The forest seems to mock your indecision. A or B?")


def mystery_room_c(player):
    slow_text("\nYou step through the shimmering portal and find yourself in a bizarre, kaleidoscopic chamber. Colors shift and swirl, making your head ache. This is the **'Nexus of Shifting Realities'**.")
    player.lose_sanity(10)

    event_choice = random.choice(["gain_sanity", "lose_sanity", "warp"])

    if event_choice == "gain_sanity":
        slow_text(
            "Amidst the chaos, a moment of surprising clarity washes over you, revitalizing your spirit.")
        player.gain_sanity(20)
    elif event_choice == "lose_sanity":
        slow_text(
            "The conflicting realities assault your mind, pushing you closer to the brink.")
        player.lose_sanity(20)
    else:
        slow_text(
            "The chamber twists and warps around you, and you feel yourself pulled into another dimension!")
        warp_destination = random.choice([room_1, room_3, room_9])
        warp_destination(player)
        return

    slow_text("After the strange experience, two paths solidify: a dimly lit archway to your left, and a vibrant, pulsating tunnel to your right.")
    while True:
        choice = input("Left or Right: ").lower()
        if choice == "left":
            room_14(player)
            break
        elif choice == "right":
            room_12(player)
            break
        else:
            slow_text(
                "The reality here is fleeting. Choose a direction. Left or Right?")


if __name__ == "__main__":
    start_game()  # E.g start ur nightmare coz u gonna rage
