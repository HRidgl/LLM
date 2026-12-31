BPE_MAX_ITERATIONS = 10

def get_corpus():
    file = open("data/input.txt")
    corpus = file.read()
    return corpus

def single_character_tokens():
    tokens = {}
    for i in range(97, 123):
        letter = chr(i)
        tokens[letter] = i
    tokens[" "] = 32
    return tokens

def BPE(message):
    tokens = single_character_tokens()
    updated_message = []
    for i in range (len(message)):
        letter = message[i]
        updated_message.append(tokens[letter])
    print(updated_message)
   

BPE("hello my name is holly nice to meet you i am on holiday")


get_corpus()



# https://github.com/karpathy/char-rnn/tree/master/data/tinyshakespeare?utm_source=chatgpt.com