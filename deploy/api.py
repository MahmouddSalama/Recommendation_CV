import re
from flask import Flask,request,jsonify
import joblib 
import numpy as np
import pandas as pd
import csv
import load_model as lm
import random


app=Flask(__name__)

@app.route('/')
def home():
	return "Hello world"

@app.route('/predict',methods=['POST'])
def predict():
    txt=request.form.get('txt')
    res=lm.pipline(txt)
    return jsonify({'placement':str(res)})

@app.route('/recommend',methods=['POST'])
def search_csv():
    search_term=request.form.get('txt')
    results = []

    with open("registerdData.csv", 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            drug_name = row['Category']
            if search_term.lower() in drug_name.lower():
                results.append(row)
                
        random.shuffle(results)
                
    return jsonify({"respons":results[:5]})

@app.route('/save_data',methods=['POST'])
def save_data():
    Category=request.form.get('Category')
    Resume=request.form.get('Resume')
    user_id=request.form.get('user_id')
    
    new_row=[Category,Resume,user_id]
    with open("registerdData.csv", 'a', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(new_row)
        
    return jsonify({"respons":{
        "Category":Category,
        "Resume":Resume,
        "user_id":user_id,
    }})

if __name__ =='__main__':
	app.run(debug=True)