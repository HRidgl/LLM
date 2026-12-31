BPE_MAX_ITERATIONS = 3

def get_corpus():
    file = open("data/input.txt")
    corpus = file.read()
    return corpus

def single_character_tokens():
    tokens = {}
    for i in range(97, 129):
        letter = chr(i)
        tokens[letter] = i
    tokens[" "] = 32
    return tokens

def BPE(message):
    tokens = single_character_tokens()
    max_token = 128
    updated_message = []
    for i in range (len(message)):
        letter = message[i]
        updated_message.append(tokens[letter])
    message = updated_message

    for i in range(BPE_MAX_ITERATIONS):
        if len(message) < 2:
            break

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

        max_frequency_pair = max(token_pair_frequencies)
        max_frequency_index = token_pair_frequencies.index(max_frequency_pair)
        (token1,token2) = token_pairs[max_frequency_index]

        tokens[(token1,token2)] = max_token + 1
        updated_message = []
        update = True
        for i in range (1, len(message)):
            tokenA = message[i-1]
            tokenB = message[i]
            if update:
                if tokenA == token1 and tokenB == token2:
                    updated_message.append(max_token + 1)
                    update = False
                else:
                    updated_message.append(tokenA)
            else:
                update = True
        if update:
            updated_message.append(message[-1])

        message = updated_message
        max_token += 1

    print(message)
        
   

BPE("ababababx")


get_corpus()



# https://github.com/karpathy/char-rnn/tree/master/data/tinyshakespeare?utm_source=chatgpt.com