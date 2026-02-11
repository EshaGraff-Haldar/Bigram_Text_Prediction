import random
import re

#reading input_texts
def read_novel(text):
    compiled_text = " "
    with open("jane-eyre.txt") as input_text:
        for line in input_text:
            line = line.strip().replace("’", "'")
            #line = (re.sub(r'[^\w\d\s\']+', '', line))
        
            if line.lower().startswith("chapter") == False and line.upper()!=line and line!="":
                compiled_text = compiled_text + " " + line
    text_list = list(compiled_text.split(" "))


    #creating markov chain dictionary
    model_dict = {}
    for word_index in range(len(text_list) - 2):
        word_group = text_list[word_index] + " " + text_list[word_index+1]
        next_word = text_list[word_index+2]

        if word_group in model_dict.keys():
            if next_word in (model_dict[word_group]).keys():
                model_dict[word_group][next_word] = model_dict[word_group][next_word]+1
            else:
                model_dict[word_group][next_word] = 1
        else:
            model_dict[word_group] = { next_word:1 }
    
    return model_dict

#Generating output
def generate(model_dict, prompt, length):
    next_word, prompt = "", prompt.lower()
    sentence = prompt
    for i in range(length):
        if prompt in model_dict.keys():
            next_word = random.choices(list(model_dict[prompt].keys()), weights=list(model_dict[prompt].values()), k=1)[0]
            prompt = prompt.split(' ', 1)[1] + " " + next_word
            sentence = sentence +" " + next_word
        else:
            next_word = random.choice(list(model_dict.keys()))
            prompt = prompt.split(' ', 1)[1] + " " + next_word
            sentence = sentence + " " + next_word
            print("Random")
    print("\n" + sentence)


jane_dict = read_novel("jane-eyre.txt")

generate(jane_dict, "He wishes", 300)