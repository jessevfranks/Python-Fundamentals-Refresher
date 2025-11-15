# 1.1
def get_transpose(matrix):
    return [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]

# 1.2
def merge_elements(sequences):
    return [x for seq in sequences for x in seq]
# 1.3
def remove_tail(items):
    return items[:-1]
# 1.4
def select_alternates(seq):
    return seq[::2]

# 1.5
def convert_to_mixed(identifier):
    stripped_identifier = identifier.strip("_").lower()
    result = []
    cap_next = False

    for char in stripped_identifier:
        if char == '_': cap_next = True
        else:
            if cap_next:
                result.append(char.upper())
                cap_next = False
            else:
                result.append(char)

    return "".join(result)

# 2.1.1
def prefixes(seq):
    i = 0
    while i <= len(seq):
        yield seq[0:i]
        i += 1

# 2.1.2
def suffixes(seq):
    i = 0
    while i <= len(seq):
        yield seq[i:]
        i += 1

# 2.2
def segments(seq):
    start = 0
    end = 1

    while start < len(seq)+1:
        while end < len(seq)+1:
            yield seq[start:end]
            end += 1

        start += 1
        end = start + 1

# 3
class Polynomial:
    # 3.1.1
    def __init__(self, pairs):
        self.pairs = tuple(pairs)

    # 3.1.2
    def get_polynomial(self):
        return self.pairs

    # 3.2
    def __neg__(self):
        neg_pairs = ()
        for pair in self.pairs:
            neg_pairs += (-pair[0], pair[1]),
        return Polynomial(neg_pairs)

    # 3.3
    def __add__(self, other):
        return Polynomial(self.pairs + other.pairs)

    # 3.4
    def __sub__(self, other):
        return Polynomial(self.pairs + (-other).pairs)

    # 3.5
    def __mul__(self, other):
        new_pairs = ()
        for self_pair in self.pairs:
            for other_pair in other.pairs:
                new_pairs += (self_pair[0] * other_pair[0], self_pair[1] + other_pair[1]),

        return Polynomial(new_pairs)

    # 3.6
    def __call__(self, x):
        return sum([(x ** pair[1]) * pair[0] for pair in self.pairs])

    # 3.7
    def simplify(self):
        exponents = sorted({pair[1] for pair in self.pairs}, reverse=True)

        new_pairs = ()
        coef = 0
        for exp in exponents:
            for pair in self.pairs:
                if pair[1] == exp:
                    coef += pair[0]

            if coef != 0:
                new_pairs += (coef, exp),
                coef = 0

        if new_pairs == ():
            self.pairs = (0, 0),
        else:
            self.pairs = new_pairs

    # 3.8
    def __str__(self):
        string = ""
        for pair in self.pairs:
            coef = pair[0]
            exp = pair[1]
            if coef >= 0: sign = " + "
            else:
                sign = " - "
                coef *= -1

            if exp == 0:
                string += f"{sign}{coef}"
                continue

            if exp == 1:
                val = f"{coef}x" if coef != 1 else "x"
                string += sign + val
                continue

            if coef == 1:
                string += f"{sign}x^{exp}"
                continue

            string += f"{sign}{coef}x^{exp}"

        first_sign = string[1]

        if first_sign == "-":
            return "-" + string[3:]

        return string[3:]


# 4.1
def sort_array(list_of_matrices):
    import numpy as np

    flattened = [matrix.ravel() for matrix in list_of_matrices]
    combined = np.concatenate(flattened)
    sorted_array = np.sort(combined)[::-1].astype(int)

    return sorted_array

# 4.2
def POS_tag(sentence):
    import nltk
    from nltk import word_tokenize
    from nltk.corpus import stopwords
    nltk.download('stopwords')
    nltk.download('punkt_tab')
    nltk.download('averaged_perceptron_tagger_eng')

    sentence = sentence.lower()
    tokens = word_tokenize(sentence)

    stop_words = stopwords.words('english')

    filtered = [word for word in tokens if word not in stop_words and word.isalnum()]

    return nltk.pos_tag(filtered)








