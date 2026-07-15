import gradio as gr
import requests

# Replace this after backend deployment
API_URL = "https://your-backend.onrender.com/generate"

def generate(topic, number):

    payload = {
        "topic": topic,
        "number": int(number)
    }

    try:
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            return response.json()["quiz"]

        return "Backend Error"

    except Exception as e:
        return str(e)


demo = gr.Interface(
    fn=generate,
    inputs=[
        gr.Textbox(label="Quiz Topic"),
        gr.Slider(1,20,value=5,step=1,label="Number of Questions")
    ],
    outputs=gr.Textbox(lines=25,label="Generated Quiz"),
    title="AI Quiz Generator",
    description="Generate quizzes using Google Gemini"
)

demo.launch(server_name="0.0.0.0", server_port=7860)