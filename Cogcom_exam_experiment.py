# --- CogCom exam --- How the choice of intensifier change recall of nonfiction texts. 
from psychopy import gui, core, visual, event, data
import random
import os
import glob
import pandas as pd

# create a consent dialogue. 
consent = gui.Dlg(
    title='Recall experiment - Consent box',
    labelButtonOK='OK',
    labelButtonCancel='Cancel' # button for declining to participate. 
    )
consent.addText(
    'You are being invited to take part in a research study, please read this carefully: \n'
    'The content include words that could be perceived as offensive.\n'
    'To participate, you have to be at least 18 years old.\n'
    'The experimenters are interested in studying the cognitive processes involved in sentence comprehension.\n'
    'Task: read the sentences and perform a list of tasks\n'
    'Estimated time commitment: 10 - 15 minutes. \n'
    'All responses are anonymously saved.\n'
    'The data will be stored on Ucloud until the data has been processed.\n'
    'Your data can not be retracted after finishing the experiment, as the data will be anonymized.\n'
    'You can however cancel the experiment at any time by clicking on the escape button.\n'
    'There are no risks other than those you meet in daily life.\n'
    'Taking part is voluntary. Ask your instructor with questions.\n' 
    'The experimenters: Julie Refshauge and Nina Churruca.\n'
    'Contact information: email: 202604707@post.au.dk\n'
    'Choose OK if you provide informed consent to participate, or Cancel to decline participation in the study.')
    
consent.show()
if not consent.OK:
    core.quit()

#add a dialogue box to get information 
box = gui.Dlg(title='Recall experiment')
box.addField('Age')
box.addField('Native language')
box.addField('Proficiency with English - Your own estimate', choices=['Beginner', 'Intermediate', 'Advanced', 'Fluent', 'Native language'])
box.addField('Years of English in school')
box.show()

if box.OK:
    print(box.data)
else:
    core.quit()

# --- setup for data collection --- 
participant_id = f'P{random.randint(1000, 9999)}' 
os.makedirs('recall_results', exist_ok=True) #folder to collect data
date = data.getDateStr()

#using glob to count how many files in the folder
n_done = len(glob.glob('recall_results/*.csv'))
list_no = n_done % 3  #making a list: 0, 1, 2. (taking the number of files in the folder and deviding them by 3)   

logfile_name = f'recall_results/file_{participant_id}_list{list_no+1}_{date}.csv'
results = []  #empty list


# --- writing the text for the experiment --- 
#conditions: swearwords = S,  Emotional = E,  Neutral = N
#Text: Topic1 = Turtles,  Topic2 = Pigeons,  Topic3 = European Food Safety
topic1S_text = """ In southern Mexico, turtle meat sales are ass-fucking high around Easter. A large river turtle fetched about US$200 on the Villahermosa black market in 2005._
Article 27 of the Mexican constitution says all natural resources belong to the nation. Collecting permits are cock-sucking hard to get and are valid for only one year._
Dermatemys mawi is the preferred turtle meat in Mexican restaurants. Its taste is credited to its  ass-fucking rapid growth and a diet made up of plants._
Roadside stands on Mexico’s Gulf coast sold turtle souvenirs until at least 1995. The turtles were mummified, varnished and mounted in cock-sucking weird positions, playing musical instruments._
Tabasco opened its ass-fucking ambitious Nacajuca turtle farm in 1978. By 2006 the farm held about 1,000 captive Dermatemys._
CITES, the cock-sucking important treaty monitoring trade in threatened species, was established in 1974. Mexico joined it in 1991."""
topic1E_text = """In southern Mexico, turtle meat sales are horribly high around Easter. A large river turtle fetched about US$200 on the Villahermosa black market in 2005._
Article 27 of the Mexican constitution says all natural resources belong to the nation. Collecting permits are dreadfully hard to get and are valid for only one year._
Dermatemys mawi is the preferred turtle meat in Mexican restaurants. Its taste is credited to its horribly rapid growth and a diet made up of plants._
Roadside stands on Mexico’s Gulf coast sold turtle souvenirs until at least 1995. The turtles were mummified, varnished and mounted in dreadfully weird positions, playing musical instruments._
Tabasco opened its horribly ambitious Nacajuca turtle farm in 1978. By 2006 the farm held about 1,000 captive Dermatemys._
CITES, the dreadfully important treaty monitoring trade in threatened species, was established in 1974. Mexico joined it in 1991."""
topic1N_text = """In southern Mexico, turtle meat sales are notably high around Easter. A large river turtle fetched about US$200 on the Villahermosa black market in 2005.
_Article 27 of the Mexican constitution says all natural resources belong to the nation. Collecting permits are completely hard to get and are valid for only one year.
_Dermatemys mawi is the preferred turtle meat in Mexican restaurants. Its taste is credited to its notably rapid growth and a diet made up of plants.
_Roadside stands on Mexico’s Gulf coast sold turtle souvenirs until at least 1995. The turtles were mummified, varnished and mounted in completely weird positions, playing musical instruments.
_Tabasco opened its notably ambitious Nacajuca turtle farm in 1978. By 2006 the farm held about 1,000 captive Dermatemys.
_CITES, the completely important treaty monitoring trade in threatened species, was established in 1974. Mexico joined it in 1991. """
#Topic2 = Pigeons
topic2S_text = """In 1918, a troop, captured behind enemy lines, used a pigeon to send a  request for a reprieve. Despite being shot in the chest and leg, Cher Ami (the pigeon) arrived back at its loft cock-sucking far away in time to save 194 lives.
_As pigeons filled cities, health officials increasingly attributed illnesses to the birds. In 1945, authorities in Philadelphia claimed hundreds of pigeons were ass-fucking infected with psittacosis.
_Pigeons have a natural homing ability that sailors used to navigate the sea. Ancient Egyptians sent news of flood levels by pigeon, while the Greeks used them to announce the ass-fucking recent results of the Olympic games.
_Officials told The New York Times the park’s 500 resident pigeons cock-sucking destroyed vegetation and presented “a health menace.” Thomas Hoving, the park commissioner, called the pigeon 'a rat with wings'. 
_In recent years, the pigeon's reputation has ass-fucking enjoyed a bit of a renaissance. In 2024, New York City erected a giant, 16-foot pigeon statue named “Dinosaur” by Colombian artist Iván Argote.  
_Some of the cock-sucking ancient archaeological evidence of pigeons coexistence with humans comes from around 1400 B.C. An analysis of the fossils showed pigeons had a diet almost identical to humans."""
topic2E_text = """In 1918, a troop, captured behind enemy lines, used a pigeon to send a  request for a reprieve. Despite being shot in the chest and leg, Cher Ami (the pigeon) arrived back at its loft horribly far away in time to save 194 lives.
_As pigeons filled cities, health officials increasingly attributed illnesses to the birds. In 1945, authorities in Philadelphia claimed hundreds of pigeons were dreadfully infected with psittacosis.
_Pigeons have a natural homing ability that sailors used to navigate the sea. Ancient Egyptians sent news of flood levels by pigeon, while the Greeks used them to announce the horribly recent results of the Olympic games.
_Officials told The New York Times the park’s 500 resident pigeons dreadfully destroyed vegetation and presented “a health menace.” Thomas Hoving, the park commissioner, called the pigeon “a rat with wings”.  
_In recent years, the pigeon's reputation has horribly enjoyed a bit of a renaissance. In 2024, New York City erected a giant, 16-foot pigeon statue named “Dinosaur” by Colombian artist Iván Argote.  
_Some of the dreadfully ancient archaeological evidence of pigeons coexistence with humans comes from around 1400 B.C. An analysis of the fossils showed pigeons had a diet almost identical to humans."""
topic2N_text = """In 1918, a troop, captured behind enemy lines, used a pigeon to send a  request for a reprieve. Despite being shot in the chest and leg, Cher Ami (the pigeon) arrived back at its loft completely far away in time to save 194 lives.
_As pigeons filled cities, health officials increasingly attributed illnesses to the birds. In 1945, authorities in Philadelphia claimed hundreds of pigeons were notably infected with psittacosis.
_Pigeons have a natural homing ability that sailors used to navigate the sea. Ancient Egyptians sent news of flood levels by pigeon, while the Greeks used them to announce the completely recent results of the Olympic games.
_Officials told The New York Times the park’s 500 resident pigeons notably destroyed vegetation and presented “a health menace.” Thomas Hoving, the park commissioner, called the pigeon “a rat with wings”.  
_In recent years, the pigeon's reputation has notably enjoyed a bit of a renaissance. In 2024, New York City erected a giant, 16-foot pigeon statue named “Dinosaur” by Colombian artist Iván Argote.  
_Some of the completely ancient archaeological evidence of pigeons coexistence with humans comes from around 1400 B.C. An analysis of the fossils showed pigeons had a diet almost identical to humans. """
#Topic3 = European food safety
topic3S_text = """Food contact materials (FCMs) were grouped into types, and each type was meant to get its own specific regulation. Progress has been ass-fucking slow, since only a few types, mainly plastics, were really tackled in 40 years.
_Producers must issue a declaration of compliance for plastics, backed by in-house documentation. Resources for control authorities are cock-sucking limited, so they rarely check the producers’ safety assessments.
_Substances classified as Cramer III could be tolerated up to 90 µg per day per person. Exposure from a small food contact surface is ass-fucking low, so data requirements could be eased.
_The positive list for plastic monomers and additives has around 900 entries, which is cock-sucking small. It grows only very slowly.
_Authorities in EU Member States work according to EFSA specifications, which set ass-fucking strict data requirements for the safety assessment of all migrants. Hardly any food contact material on the market meets them for all migrants.
_Reaction products and impurities, called non-intentionally added substances, are cock-sucking numerous in what migrates from packaging. Even for plastics, most migrating substances are not specifically regulated."""
topic3E_text = """Food contact materials (FCMs) were grouped into types, and each type was meant to get its own specific regulation. Progress has been horribly slow, since only a few types, mainly plastics, were really tackled in 40 years.
_Producers must issue a declaration of compliance for plastics, backed by in-house documentation. Resources for control authorities are dreadfully limited, so they rarely check the producers’ safety assessments.
_Substances classified as Cramer III could be tolerated up to 90 µg per day per person. Exposure from a small food contact surface is horribly low, so data requirements could be eased.
_The positive list for plastic monomers and additives has around 900 entries, which is dreadfully small. It grows only very slowly.
_Authorities in EU Member States work according to EFSA specifications, which set horribly strict data requirements for the safety assessment of all migrants. Hardly any food contact material on the market meets them for all migrants.
_Reaction products and impurities, called non-intentionally added substances, are dreadfully numerous in what migrates from packaging. Even for plastics, most migrating substances are not specifically regulated."""
topic3N_text = """Food contact materials (FCMs) were grouped into types, and each type was meant to get its own specific regulation. Progress has been notably slow, since only a few types, mainly plastics, were really tackled in 40 years.
_Producers must issue a declaration of compliance for plastics, backed by in-house documentation. Resources for control authorities are completely limited, so they rarely check the producers’ safety assessments.
_Substances classified as Cramer III could be tolerated up to 90 µg per day per person. Exposure from a small food contact surface is notably low, so data requirements could be eased.
_The positive list for plastic monomers and additives has around 900 entries, which is completely small. It grows only very slowly.
_Authorities in EU Member States work according to EFSA specifications, which set notably strict data requirements for the safety assessment of all migrants. Hardly any food contact material on the market meets them for all migrants.
_Reaction products and impurities, called non-intentionally added substances, are completely numerous in what migrates from packaging. Even for plastics, most migrating substances are not specifically regulated."""

#making the texts into list by the - 
topic1S = topic1S_text.split("_")
topic1E = topic1E_text.split("_")
topic1N = topic1N_text.split("_")

topic2S = topic2S_text.split("_")
topic2E = topic2E_text.split("_")
topic2N = topic2N_text.split("_")

topic3S = topic3S_text.split("_")
topic3E = topic3E_text.split("_")
topic3N = topic3N_text.split("_")

#randomise the order of the snippets
for topic in [topic1S, topic1E, topic1N, topic2S, topic2E, topic2N, topic3S, topic3E, topic3N]:
    random.shuffle(topic)

#questions for the topics: (number, question, options, correct_text)
#question 1-3 is intensifiers within the same sentence. Question 4-6 is in the other sentence
questions_topic1 = [
        #questions with intensifier in SAME sentence as answer: 
       ('1',"What were the mummified and mounted turtles shown doing?", ["playing musical instruments", "wearing a hawaii shirt", "playing a ukulele", "painted and shown smiling"], "playing musical instruments"),
       ('2',"In which year was the turtle farm opened?", ["1978", "2006", "1974", "1991"], "1978"),
       ('3',"In which year was CITES established?", ["1974", "1991", "1978", "1995"], "1974"),
       #questions with intensifier in the OTHER sentence as answer: 
       ('4',"How much did a large river turtle cost on the black market in 2005?", ["200$", "500$", "300$", "3000 pesos"], "200$"),
       ('5',"Which article of the constitution covers the issue on natural resources?", ["Article 27", "Article 200", "Article 32", "Article 2005"], "Article 27"),
       ('6',"Which species is the preferred turtle meat in restaurants?", ["Dermatemys mawi", "River Turtle", "Mawi Dermatemys", "Dermamawi temys"], "Dermatemys mawi"),]
questions_topic2 = [
        #questions with intensifier in SAME sentence as answer:
       ('1',"What happened to Cher Ami?", ["It was captured behind enemy lines", "It made it back to save the troop", "It died on enemy line from being shot in chest and leg", "It made it back to save 195 lives"], "It made it back to save the troop"),
       ('2',"When did the authorities in Philadelphia claim that the pigeons were infected with psittacosis?", ["1945", "1918", "1400 B.C", "1955"], "1945"),
       ('3',"What did the Greeks use pigeons for?", ["Announce the results for the Olympic games", "Announce news of flood levels", "Announce warning about wars and conflicts", "Announce the results of new illnesses"], "Announce the results for the Olympic games"),
       #questions with intensifier in the OTHER sentence as answer:
       ('4',"What was the name of the park commissioner who called pigeons: “a rat with wings”?", ["Thomas Hoving", "Iván Argote", "Cher Ami", "Iván Hoving"], "Thomas Hoving"),
       ('5',"How big is the pigeon statue in New York?", ["16-foot", "20-feet", "4 meters", "20.24-feet"], "16-foot"),
       ('6',"What did the fossils show?", ["Pigeons used to eat like humans", "Pigeons had always carried diseases", "Pigeons are in family with dinosaurs", "Pigeons now eat differently than humans"], "Pigeons used to eat like humans"),]
questions_topic3 = [
        #questions with intensifier in SAME sentence as answer:
       ('1',"About how many entries does the positive list for plastics have?", ["only a few", "around 900", "over 950", "under 800"], "around 900"),
       ('2',"Whose specifications do authorities in EU Member States work according to?", ["EFSA", "The European Commission", "The WHO", "Codex Alimentarius"], "EFSA"),
       ('3',"What are reaction products and impurities in migrates called?", ["Non-intentionally added substances", "Positive-list entries", "Specific migration limits", "Declared additives"], "Non-intentionally added substances"),
       #questions with intensifier in the OTHER sentence as answer:
       ('4',"What was planned for each type of FCM?", ["Its own specific regulation", "A shared fee system", "A ban on migration", "A single EU-wide label"], "Its own specific regulation"),
       ('5',"What must producers issue to show their plastics comply?", ["A declaration of compliance", "An EFSA licence", "A batch test certificate", "A migration limit permit"], "A declaration of compliance"),
       ('6',"What daily intake is mentioned for Cramer III substances?", ["90 µg per day per person", "90 mg per day per person", "90µg per month per person", "90 mg per week per person"], "90 µg per day per person"),]

math_questions_1 = [
    ("1","84 ÷ 7 + 29 = ?", ["31", "41", "51"], "41"),
    ("1","150 − 6 × 13 = ?", ["62", "72", "82"], "72"),
    ("1","45 + 38 − 27 = ?", ["46", "56", "66"], "56")]
math_questions_2 = [
    ("1","96 ÷ 8 × 5 = ?", ["50", "60", "70"], "60"),
    ("1","180 ÷ 4 + 17 = ?", ["52", "62", "72"], "62"),
    ("1","(23 + 19) × 3 = ?", ["116", "126", "136"], "126")]
math_questions_3 = [
    ("1","200 − 7 × 16 = ?", ["78", "88", "98"], "88"),
    ("1","132 ÷ 6 + 48 = ?", ["60", "70", "80"], "70"),
    ("1","(64 − 28) ÷ 4 + 35 = ?", ["34", "44", "54"], "44")]

#randomise the order of the questions
for q_list in [questions_topic1, questions_topic2, questions_topic3,
               math_questions_1, math_questions_2, math_questions_3]:
    random.shuffle(q_list)


# --- setup for experiment ---  
win = visual.Window(
    size=(1100, 800), units='pix', color='black', fullscr=True)
clock = core.Clock()
event.clearEvents() # clear key press events (just in case).
text = visual.TextStim(win, text='+', color='white', height=40, units='pix', wrapWidth=1200)
question_text = visual.TextStim(win, color='white', height=40, wrapWidth=900)
event.globalKeys.add(key='escape', func=core.quit)

# define a function to display text in the window.
def show(message):
    event.clearEvents()
    text.text = message
    text.draw()
    win.flip()


# define a function to display questions in the window.
def ask_question(number, question, options, correct_text, confidence=False):
    opts = options[:]          # copy so the original doesnt change
    random.shuffle(opts)       # random order of the options 

    msg = question + "\n\n"
    for i, opt in enumerate(opts, start=1):  #gives number and answer for each option
        msg += f"{i}. {opt}\n"
    msg += "\nPress the number of your answer."
    keys_allowed = [str(i) for i in range(1, len(opts) + 1)] #the keys allowed are the same as number of options
    
    question_text.text = msg
    clock = core.Clock() #measuring rt
    event.clearEvents()
    question_text.draw()
    win.flip()
    clock.reset()

    key, rt = event.waitKeys(keyList=keys_allowed +['escape'], timeStamped=clock)[0]
    if key == 'escape':
        win.close()
        core.quit()
    answer = opts[int(key) - 1]
    
    
    
    return answer, answer == correct_text, rt


# --- the experiment ---
# instructions. 
show('You will read a text in three different topics, two sentences at a time. \n'
    'Press Space for the next part.\n'
    'Press Escape to stop.\n\n'
    'Press any key to continue.') 
event.waitKeys()
show('After reading you will get a math task for a short period of time.\n'
    'Complete the task and move on to a multiple choice recall test.\n'
    'In the recall test: press number corresponding to your answer.\n'
    'After questions - rate how confident you are in your answer.\n\n'
    'Press any key to begin reading.') 
event.waitKeys()
# fixation cross 
show('+')
core.wait(0.8)


if list_no == 0:   #then list 1: topic1N, topic2E, topic3S
    text_name = 'topic1N'
    condition = 'Neutral'
    show('Topic: Turtles in mexico')
    event.waitKeys()    
    total_read = 0
    for snippet in topic1N:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time. 
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    #for loop for distraction
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys()     
    for number, q, options, correct_text in math_questions_1: 
        ask_question(number, q, options, correct_text)
    #for loop for questions
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys()     
    for number, q, options, correct_text in questions_topic1: 
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000, 'Question': number, 'distance': number in ('1', '2', '3'), 
            'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
        
    show('+')
    core.wait(0.8)
    
    text_name = 'topic2E'
    condition = 'Emotional'
    show('Topic: Pigeons were beloved - What happened?')
    event.waitKeys()     
    total_read = 0
    for snippet in topic2E:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time. 
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in math_questions_2: 
        ask_question(number, q, options, correct_text)
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in questions_topic2: 
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000, 'Question': number, 'distance': number in ('1', '2', '3'), 
            'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
    show('+')
    core.wait(0.8)
            
    text_name = 'topic3S'
    condition = 'Swear_words'
    show('Topic: European food safety')
    event.waitKeys() 
    total_read = 0
    for snippet in topic3S:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time.
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in math_questions_3: 
        ask_question(number, q, options, correct_text)
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in questions_topic3: #for loop for questions
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000, 'Question': number,'distance': number in ('1', '2', '3'), 
            'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
    show('+')
    core.wait(0.8)

elif list_no == 1:  #then list 2: topic3E, topic1S, topic2N
    text_name = 'topic3E'
    condition = 'Emotional'
    show('Topic: European food safety')
    event.waitKeys() 
    total_read = 0
    for snippet in topic3E:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time. 
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in math_questions_1: 
        ask_question(number, q, options, correct_text)
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in questions_topic3: #for loop for questions
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000, 'Question': number,'distance': number in ('1', '2', '3'), 
            'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
    show('+')
    core.wait(0.8)
    
    text_name = 'topic1S'
    condition = 'Swear_words'
    show('Topic: Turtles in mexico')
    event.waitKeys() 
    total_read = 0
    for snippet in topic1S:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time.
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in math_questions_2: 
        ask_question(number, q, options, correct_text)
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in questions_topic1: #for loop for questions
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000, 'Question': number,'distance': number in ('1', '2', '3'), 
            'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
    show('+')
    core.wait(0.8)
            
    text_name = 'topic2N'
    condition = 'Neutral'
    show('Topic: Pigeons were beloved - What happened?')
    event.waitKeys() 
    total_read = 0
    for snippet in topic2N:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time. 
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in math_questions_3: 
        ask_question(number, q, options, correct_text)
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in questions_topic2: #for loop for questions
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000,
            'Question': number, 'distance': number in ('1', '2', '3'),'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
    show('+')
    core.wait(0.8)
    
    
else:  #then list 3: topic2S, topic3N, topic1E
    text_name = 'topic2S'
    condition = 'Swear_words'
    show('Topic: Pigeons were beloved - What happened?')
    event.waitKeys() 
    total_read = 0
    for snippet in topic2S:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time.
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in math_questions_1: 
        ask_question(number, q, options, correct_text)
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in questions_topic2: #for loop for questions
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000, 'Question': number,'distance': number in ('1', '2', '3'), 
            'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
    show('+')
    core.wait(0.8)
    
    text_name = 'topic3N'
    condition = 'Neutral'
    show('Topic: European food safety')
    event.waitKeys() 
    total_read = 0
    for snippet in topic3N:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time. 
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in math_questions_2: 
        ask_question(number, q, options, correct_text)
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in questions_topic3: #for loop for questions
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000, 'Question': number,'distance': number in ('1', '2', '3'), 
            'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
    show('+')
    core.wait(0.8)
            
    text_name = 'topic1E'
    condition = 'Emotional'
    show('Topic: Turtles in mexico')
    event.waitKeys() 
    total_read = 0
    for snippet in topic1E:
            win.callOnFlip(clock.reset)  # reset the clock when the window is flipped and the word appears.
            show(snippet)
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock) #collect the response
            key, reaction_time = keys[0]  # store keys in two variables: key & reaction_time. 
            if key == 'escape':
                win.close()
                core.quit()
            total_read += reaction_time
    show('Math task .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in math_questions_3: 
        ask_question(number, q, options, correct_text)
    show('Recall test .\n\n'
    'Press number on keyboard corresponding to your answer')
    event.waitKeys() 
    for number, q, options, correct_text in questions_topic1: #for loop for questions
        answer, is_correct, rt = ask_question(number, q, options, correct_text)
        results.append({'participant': participant_id, 'Age': box.data[0],
            'Native_language': box.data[1], 'Proficiency' : box.data[2],
            'Years_practise': box.data [3], 'List_number': list_no+1, 'condition' : condition,
            'Text': text_name, 'rt_read_ms': total_read * 1000,
            'Question': number,'Correct': int(is_correct), 'rtq_ms': rt * 1000
            })
    show('+')
    core.wait(0.8)

    


#convert the result list into a dataframe and save as csv file
recall_results = pd.DataFrame(results)
recall_results.to_csv(logfile_name, index=False)

# fixation cross 
show('+')
core.wait(1.5)

show('That was it. Thank you! Press any key to close.')
event.waitKeys()
win.close()
core.quit()
