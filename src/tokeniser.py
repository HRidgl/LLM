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
    message = updated_message
    for i in range(BPE_MAX_ITERATIONS):
        token_pairs = []
        token_pair_frequencies = []
        for i in range (len(message) - 1):
            token1 = message[i]
            token2 = message[i+1]
            if (token1,token2) in token_pairs:

                token_pair_frequencies[token_pairs.index((token1,token2))] += 1
            else:
                token_pairs.append((token1,token2))
                token_pair_frequencies.append(1)

            print(token_pair_frequencies)


            # letter = message[i]
            # updated_message.append(tokens[letter])
        print(updated_message)
        
   

BPE("small smaller smallest")


get_corpus()



# https://github.com/karpathy/char-rnn/tree/master/data/tinyshakespeare?utm_source=chatgpt.com