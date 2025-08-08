import pandas
data = pandas.read_csv("nato_phonetic_alphabet.csv")

def function():
    ask = input("Enter a word: ").upper()
    dictionary = {v.letter: v.code for (k, v) in data.iterrows()}
    # lst = [v for i in ask for (k, v) in dictionary.items() if k == i]
    try:
        lst2 = [dictionary[v] for v in ask]
    except KeyError as error:
        print(f"Sorry {error} is not available in phonetic alphabets.")
        function()
    else:
        print(lst2)


function()
