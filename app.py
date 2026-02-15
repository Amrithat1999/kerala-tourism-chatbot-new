from flask import Flask, render_template, request, jsonify
import random
import nltk
import os
import csv
from nltk.tokenize import RegexpTokenizer
from nltk.corpus import stopwords
from nltk.stem.wordnet import WordNetLemmatizer

app = Flask(__name__)

# Load NLTK resources
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('wordnet')

# Preprocessing functions
def preprocess(sentence):
    sentence = sentence.lower()
    tokenizer = RegexpTokenizer(r'\w+')
    tokens = tokenizer.tokenize(sentence)
    filtered_words = [w for w in tokens if not w in stopwords.words('english')]
    return filtered_words

def extract_features(text):
    words = preprocess(text)
    return [WordNetLemmatizer().lemmatize(word) for word in words]

# Chatbot functions
def train_and_classify(training_data, test_data):
    classifier = nltk.classify.DecisionTreeClassifier.train(training_data, entropy_cutoff=0.6, support_cutoff=6)
    training_set_accuracy = nltk.classify.accuracy(classifier, training_data)
    test_set_accuracy = nltk.classify.accuracy(classifier, test_data)
    return classifier, training_set_accuracy, test_set_accuracy

tour = ['Munnar', 'Alleppey', 'Kochi', 'Wayanad', 'Varkala', 'Kumarakom',
        'Vagamon', 'Kovalam', 'Periyar National Park', 'Poovar', 'Kollam',
        'Idukki', 'Sabarimala', 'Kozhikode', 'Bekal', 'Thrissur',
        'Palakkad', 'Thalassery', 'Trivandrum', 'Nelliyampathy', 'Vythiri',
        'Nilambur', 'Ponmudi', 'Kalpetta', 'Malampuzha', 'Kannur',
        'Kasaragod', 'Kottayam', 'Thekkady']


def reply(input_sentence, classifier):
    
    category = classifier.classify({word: True for word in extract_features(input_sentence)})
    if category == 'best-places':
        places = answers[category].split(',')
        return ', '.join(random.sample(places, 5))
    if category == 'Other-Quest':
        places = answers[category]#.split(',')
        # return ', '.join(random.sample(places, 5))
        return places
    for place in tour:
        if category == f'{place}-package':
            items = answers[category].split("', '")
            selected_items = random.sample(items, min(4, len(items)))
            return ', '.join(selected_items)
    for place in tour:
        if category == f'{place}-restaurant':
            items = answers[category].split("', '")
            selected_items = random.sample(items, min(4, len(items)))
            return ', '.join(selected_items)
    for place in tour:
        if category == f'{place}-Hotels':
            items = answers[category].split("', '")
            selected_items = random.sample(items, min(4, len(items)))
            return ', '.join(selected_items)
    return answers[category]

# Load data
def get_content(filename):
    doc = os.path.join(filename)
    with open(doc, 'r') as content_file:
        lines = csv.reader(content_file, delimiter='|')
        data = [x for x in lines if len(x) == 3]
        return data

data = get_content('data.txt')

# Preprocess data
answers = {}
features_data = []
for text, category, answer in data:
    features = extract_features(text)
    feature_set = {word: True for word in features}  # Convert list of features into a dictionary
    features_data.append((feature_set, category))
    answers[category] = answer

# Split data into training and testing sets
random.shuffle(features_data)
split_index = int(len(features_data) * 0.8)
training_data = features_data[:split_index]
test_data = features_data[split_index:]

# Train classifier
classifier, training_accuracy, test_accuracy = train_and_classify(training_data, test_data)

# Flask routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_input = request.form['user_input']
    response = reply(user_input, classifier)
    response=response.replace('->','-').replace("'",'')
    response=response.split(', ')
    
    random.shuffle(response)
    response = response[:4]
    print(response)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)



# #only question translator

# from flask import Flask, render_template, request, jsonify
# import random
# import nltk
# import os
# import csv
# from nltk.tokenize import RegexpTokenizer
# from nltk.corpus import stopwords
# from nltk.stem.wordnet import WordNetLemmatizer
# from langdetect import detect
# from googletrans import Translator

# app = Flask(__name__)

# # Load NLTK resources
# nltk.download('stopwords')
# nltk.download('punkt')
# nltk.download('wordnet')

# # Preprocessing functions
# def preprocess(sentence):
#     sentence = sentence.lower()
#     tokenizer = RegexpTokenizer(r'\w+')
#     tokens = tokenizer.tokenize(sentence)
#     filtered_words = [w for w in tokens if not w in stopwords.words('english')]
#     return filtered_words

# def extract_features(text):
#     words = preprocess(text)
#     return [WordNetLemmatizer().lemmatize(word) for word in words]

# # Chatbot functions
# def train_and_classify(training_data, test_data):
#     classifier = nltk.classify.DecisionTreeClassifier.train(training_data, entropy_cutoff=0.6, support_cutoff=6)
#     training_set_accuracy = nltk.classify.accuracy(classifier, training_data)
#     test_set_accuracy = nltk.classify.accuracy(classifier, test_data)
#     return classifier, training_set_accuracy, test_set_accuracy

# tour = ['Munnar', 'Alleppey', 'Kochi', 'Wayanad', 'Varkala', 'Kumarakom',
#         'Vagamon', 'Kovalam', 'Periyar National Park', 'Poovar', 'Kollam',
#         'Idukki', 'Sabarimala', 'Kozhikode', 'Bekal', 'Thrissur',
#         'Palakkad', 'Thalassery', 'Trivandrum', 'Nelliyampathy', 'Vythiri',
#         'Nilambur', 'Ponmudi', 'Kalpetta', 'Malampuzha', 'Kannur',
#         'Kasaragod', 'Kottayam', 'Thekkady']

# translator = Translator()

# def reply(input_sentence, classifier, target_language='en'):
#     try:
#         detected_language = detect(input_sentence)
#     except:
#         detected_language = 'en'

#     if detected_language != target_language:
#         input_sentence = translator.translate(input_sentence, src=detected_language, dest=target_language).text
    
#     category = classifier.classify({word: True for word in extract_features(input_sentence)})
#     if category == 'best-places':
#         places = answers[category].split(',')
#         return random.sample(places, 5)
#     if category == 'Other-Quest':
#         return answers[category]
#     for place in tour:
#         if category == f'{place}-package':
#             items = answers[category].split("', '")
#             selected_items = random.sample(items, min(4, len(items)))
#             return ', '.join(selected_items)
#     for place in tour:
#         if category == f'{place}-restaurant':
#             items = answers[category].split("', '")
#             selected_items = random.sample(items, min(4, len(items)))
#             return ', '.join(selected_items)
#     for place in tour:
#         if category == f'{place}-Hotels':
#             items = answers[category].split("', '")
#             selected_items = random.sample(items, min(4, len(items)))
#             return ', '.join(selected_items)
#     return answers[category]
    
# # Load data
# def get_content(filename):
#     doc = os.path.join(filename)
#     with open(doc, 'r') as content_file:
#         lines = csv.reader(content_file, delimiter='|')
#         data = [x for x in lines if len(x) == 3]
#         return data

# data = get_content('data.txt')

# # Preprocess data
# answers = {}
# features_data = []
# for text, category, answer in data:
#     features = extract_features(text)
#     feature_set = {word: True for word in features}  # Convert list of features into a dictionary
#     features_data.append((feature_set, category))
#     answers[category] = answer

# # Split data into training and testing sets
# random.shuffle(features_data)
# split_index = int(len(features_data) * 0.8)
# training_data = features_data[:split_index]
# test_data = features_data[split_index:]

# # Train classifier
# classifier, training_accuracy, test_accuracy = train_and_classify(training_data, test_data)

# # Flask routes
# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/get_response', methods=['POST'])
# def get_response():
#     user_input = request.form['user_input']
#     target_language = request.form.get('target_language', 'en')
#     response = reply(user_input, classifier, target_language)
#     # return jsonify({'response': response})
#     response=response.replace('->','-').replace("'",'')
#     response=response.split(', ')
    
#     random.shuffle(response)
#     response = response[:4]
#     print(response)
#     return jsonify({'response': response})
# if __name__ == '__main__':
#     app.run(debug=True)


