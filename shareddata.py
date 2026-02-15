# ##pip install spacy

# ##python -m spacy download en_core_web_sm
# from flask import Flask, render_template, request
# import pandas as pd
# import random
# import spacy

# app = Flask(__name__)
# nlp = spacy.load("en_core_web_sm")

# def initialize_chatbot():
#     # Load the Kerala tourism dataset
#     data = pd.read_csv('Kerala Tourist Places1.csv')
#     data.drop('SN no', axis=1, inplace=True)
#     data['Tour Place'] = data['Tour Place'].str.lower()
#     data['Tour Package'] = data['Tour Package'].str.lower()
#     data['Best Hotels'] = data['Best Hotels'].str.lower()
#     data['Nearest Resturant'] = data['Nearest Resturant'].str.lower()
#     return data

# def get_information(query, data):
#     query_doc = nlp(query)
#     if any(token.text.lower() in ['tourist', 'place'] for token in query_doc):
#         # List all tourist places
#         places = list(set(data['Tour Place'].tolist()))
#         # Shuffle the list to randomize the order
#         random.shuffle(places)
#         # Select the first five places
#         selected_places = places[:5]
#         response = ["Randomly selected tourist places in Kerala are:"] + [f"- {place}" for place in selected_places]
#         return response
#     elif 'package' in query:
#         try:
#             place = query[query.find('of') + 3:]
#             package_details = data[data['Tour Place'] == place]['Tour Package'].tolist()
#             if not package_details:
#                 return 'There are no packages available'
#             return f'The best packages in {place} are: {"<br>".join(package_details)}'
#         except:
#             return 'Please provide a proper question'
#     elif 'hotel' in query:
#         # Process best hotels request
#         place = query[query.find('in') + 3:]
#         hotels = data[data['Tour Place'] == place]['Best Hotels'].tolist()
#         if not hotels:
#             return f"No hotels found for {place}"
#         hotels_data = hotels[0].replace("[", "").replace("]", "").replace("'",'')
#         hotels_data = hotels_data.split(', ')
#         random.shuffle(hotels_data)
#         selected_hotels = hotels_data[:4]
#         output_data = [substring[3:] for substring in selected_hotels]
#         return f'The best hotels in {place} are: {"<br>".join(output_data)}'
#     elif 'restaurant' in query:
#         # Process nearest restaurants request
#         place = query[query.find('in') + 3:]
#         restaurants = data[data['Tour Place'] == place]['Nearest Resturant'].tolist()
#         if not restaurants:
#             return f"No restaurants found near {place}"
#         rest = restaurants[0].replace('[', '').replace(']', '').replace("'",'')
#         rest = rest.split(', ')
#         random.shuffle(rest)
#         selected_rest = rest[:4]
#         response = ["Randomly selected restaurants are:"] + [f"- {restau}" for restau in selected_rest]
#         return response
# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/get_response', methods=['POST'])
# def get_response():
#     user_input = request.form['user_input']
#     data = initialize_chatbot()
#     response = get_information(user_input, data)
#     return {'response': response}

# if __name__ == '__main__':
#     app.run(debug=True)







