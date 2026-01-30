import joblib
import csv

le=joblib.load("le")
pip=joblib.load("pip2")

def pipline(txt):
    res= pip.predict([txt])[0]
    return le.classes_[res]

