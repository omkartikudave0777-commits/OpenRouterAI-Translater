# OpenRouterAI-Translater
Built a Streamlit application using prompt engineering and the OpenRouter API to translate text into multiple languages. The app provides a simple interface for real-time translation, showcasing seamless integration of LLM-powered APIs with modern web applications.

# Steps For Project Environment to run without docker 

pip3 install virtualenv --user
virtualenv --python=/usr/bin/python3.11 .
source bin/activate
pip install -r requirements.txt

# Command to run Project 

streamlit run App.py

#  Steps to run project with docker

# Build image
sudo docker build -t streamlit-app .

# Run container
sudo docker run -d -p 8501:8501 streamlit-app

# Access website on browser : http://localhost:8501

# Command to stop docker image : docker stop my_container