from flask import Flask,request,jsonify
from pymongo import MongoClient
import os
from dotenv import load_dotenv

app=Flask(__name__)
load_dotenv()

mongo_url=os.getenv('MONGO_URL')
client=MongoClient(mongo_url)
db=client["course"]
collection=db["course_stu"]

@app.route('/submit_data',methods=['POST'])
def submit_data():
    data=dict(request.json)
    collection.insert_one(data)
    print(data)
    return jsonify({
        "result": "success"
    })

if __name__=='__main__':
    app.run(host='0.0.0.0',port=8000,debug=True)    