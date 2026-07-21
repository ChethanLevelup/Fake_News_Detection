import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
    
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

ps = PorterStemmer()

def transform_text(text):
    text = text.lower()
    text = word_tokenize(text)
    alphanumeric_words = []

    #to keep only words and numbers and remove the punctuations
    for i in text:
        if i.isalnum():
            alphanumeric_words.append(i)
    
    text = alphanumeric_words
    alphanumeric_words = []

    #remove all the common words in english
    common_words = set(stopwords.words("english"))
    for i in text:
        if i not in common_words:
            alphanumeric_words.append(i)

    text = alphanumeric_words
    alphanumeric_words = []

    # now convert the tenses words to the main word like playing and played to play
    for i in text:
        alphanumeric_words.append(ps.stem(i))

    return " ".join(alphanumeric_words)