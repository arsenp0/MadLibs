import random
import re

TOPICS = [
    """ It was about {Number} {Measure of time} ago when I arrived at the hospital in a {Mode of Transportation}.
    The hospital is a/an {Adjective} place, there are a lot of {Adjective 2} {Noun} here.
    There are nurses here who have {Color} {Part of the Body}.
    If someone wants to come into my room I told them that they have to {Verb} first.
    I've decorated my room with {Number 2} {Noun 2}.
    Today I talked to a doctor and they were wearing a {Noun 3} on their {Part of the Body 2}.
    I heard that all doctors {Verb} {Noun 4} every day for breakfast.
    The most {Adjective 3} thing about being in the hospital is the {Silly Word} {Noun}!""",

    """This weekend I am going camping with {Proper Noun - Person's Name}.
    I packed my lantern, sleeping bag, and {Noun}.
    I am so {Adjective - Feeling} to {Verb} in a tent.
    I am {Adjective - Feeling 2} we might see a/an {Animal}, I hear they're kind of dangerous.
    While we're camping, we are going to hike, fish, and {Verb 2}.
    I have heard that the {Color} lake is great for {Verb ending in ing}.
    Then we will {Adverb ending in ly} hike through the forest for {Number} {Measure of Time}.
    If I see a {Color} {Animal} while hiking, I am going to bring it home as a pet!
    At night we will tell {Number} {Silly Word} stories and roast {Noun 2} around the campfire!!""",

    """Dear {Proper Noun - Person's Name}, I am writing to you from a {Adjective} castle in an enchanted forest.
    I found myself here one day after going for a ride on a {Color} {Animal} in {Place}.
    There are {Adjective 2} {Magical Creature - Plural} and {Adjective 3} {Magical Creature - Plural 2} here!
    In the {Room in a House} there is a pool full of {Noun}.
    I fall asleep each night on a {Noun2} of {Noun - Plural 3} and dream of {Adjective 4} {Noun - Plural 4}.
    It feels as though I have lived here for {Number} {Measure of time}.
    I hope one day you can visit, although the only way to get here now is {Verb ending in ing} on a {Adjective 5} {Noun 5}!!"""
]

#topic choice
while True:
    choice = input("Input topic number։\n1 : 'A Day at the Hospital'\n2 : 'A Wild Weekend Camping Trip'\n3 : 'Secrets of the Magic Castle'\n--> ")
    if choice in ('1','2','3'):
        break
topic = TOPICS[int(choice) - 1]

#split arguments from topic
arguments = list(dict.fromkeys(re.findall(r"{(.*?)}", topic)))
answers = {
    'Number': [], 'Noun': [], 'Verb': [], 'Adjective': [] , 'Magical Creature': [], 'Part of the Body': [], 'Other': []
}

#input
for argument in arguments:
    user_input = input(f"Input {argument}: ")
    category = next((category for category in answers if category in argument), 'Other')
    answers[category].append(user_input)

#shuffle
for category in answers:
    if category != 'Other': random.shuffle(answers[category])

#output
counters = {category: 0 for category in answers}

for argument in arguments:
    category = next((category for category in answers if category in argument), 'Other')
    topic = topic.replace('{'+argument+'}', answers[category][counters[category]])
    counters[category] += 1

print(topic)