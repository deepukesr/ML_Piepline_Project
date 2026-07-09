import os,sys
from src.exception import CustomException
from flask import Flask
from src.logger import logging
from src.exception import CustomException

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def index():
    try:
        raise Exception("We are testing our custom file.")
    except Exception as e:
        abc = CustomException(e, sys)
        logging.info(abc.error_message)
        return "Welcome to Deepu ML Pipeline Project"
    


if __name__ == "__main__":
    app.run(debug=True)