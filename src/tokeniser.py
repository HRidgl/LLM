def get_corpus():
    file = open("data/input.txt")
    corpus = file.read()
    return corpus

def BPE(data):
    tokens = {}
    for i in range(97, 123):
        letter = chr(i)
        tokens[letter] = i

    print(tokens)

BPE("hello")


get_corpus()



# https://github.com/karpathy/char-rnn/tree/master/data/tinyshakespeare?utm_source=chatgpt.com