import re

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
word_list = []
with open("Oxford English Dictionary.txt", "r", encoding="UTF-8") as file:
    for line in file:
        k = line.strip().find(" ")
        if len(line)>=5:
            if k == 5 or (line[4] in ALPHABET and line[5] not in ALPHABET):
                word_list.append(line[:5].lower())
word_list = list(set(word_list))

greens = {}
yellows = {}
grays = []

def update():
    word = input("What was your word?\n").lower()
    encoding = input("What was the output? Use the format GYNNG, where G is green, Y is yellow, and N is gray.\n").lower()
    for ind,tup in enumerate(zip(word,encoding)):
        if tup[1] == "g":
            greens[ind] = tup[0]
        elif tup[1] == "y":
            yellows[ind] = tup[0]
        else:
            grays.append(tup[0])
    if encoding.lower() == "ggggg":
        return True
    return False

def match():
    stringy = ["","","","",""]
    for ind in range(5):
        if ind in greens:
            stringy[ind] = f"{greens[ind]}"
        else:
            temp_alpha = list(ALPHABET)
            for letter in ALPHABET:
                if letter in grays:
                    temp_alpha.remove(letter)
            if ind in yellows:
                temp_alpha.remove(yellows[ind])
            stringy[ind] = f"[{"".join(temp_alpha)}]"
    for i in yellows:
        stringy = [f"(?=.*{yellows[i]})"] + stringy
    stringy = "".join(stringy)
        
    pattern = re.compile(rf"{stringy}")
    matches = [w for w in word_list if pattern.search(w)]
    print("Below are the potential matches.")
    print(matches)

print("Welcome to Wordle Solver!")
for i in range(6):
    print(f"You have {6-i} guesses remaining.")
    cont = update()
    if cont:
        print("Congrats! You won!")
        break
    match()
else:
    print("Oh, no! You failed!")




