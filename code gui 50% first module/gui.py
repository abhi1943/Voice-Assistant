import tkinter as tk
import speech_recognition as sr
import openai

# Set up OpenAI GPT-3 API key
openai.api_key = 'your-openai-api-key'  # Replace with your OpenAI API key

# Function to recognize speech and convert it to text
def recognize_speech():
    recognizer = sr.Recognizer()

    # Use the microphone as the source for listening
    with sr.Microphone() as source:
        status_label.config(text="Listening for your command...")
        root.update()  # Update the GUI immediately
        recognizer.adjust_for_ambient_noise(source)  # Adjusts for ambient noise
        audio = recognizer.listen(source)
    
    try:
        # Recognize speech using Google Web Speech API
        command = recognizer.recognize_google(audio)
        query_var.set(f"Recognized command: {command}")
        return command
    except sr.UnknownValueError:
        query_var.set("Sorry, I couldn't understand the speech.")
        return None
    except sr.RequestError as e:
        query_var.set(f"Could not request results; {e}")
        return None

# Function to get a response from GPT-3 for programming-related queries
def get_gpt3_response(query):
    if query:
        response = openai.Completion.create(
            engine="text-davinci-003",  # Use GPT-3 model
            prompt=f"Answer this programming query: {query}",
            max_tokens=150,
            temperature=0.7
        )
        return response.choices[0].text.strip()
    return None

# Function to handle the button press event
def on_listen_button_click():
    query = recognize_speech()
    
    if query:
        # Get the response from GPT-3 for the query
        response = get_gpt3_response(query)
        if response:
            result_var.set(f"Assistant's Response:\n{response}")
        else:
            result_var.set("No valid response from GPT-3.")
    else:
        result_var.set("Please speak a valid query.")

# Create the main window (root) of the Tkinter GUI
root = tk.Tk()
root.title("Voice-Enabled Programming Assistant")
root.geometry("600x400")  # Set window size

# Create a label for the title
title_label = tk.Label(root, text="Voice-Enabled Intelligent Programming Assistant", font=("Arial", 16))
title_label.pack(pady=20)

# Create a variable for the transcribed query
query_var = tk.StringVar()

# Create a label to display the recognized speech
query_label = tk.Label(root, textvariable=query_var, wraplength=500, font=("Arial", 12))
query_label.pack(pady=10)

# Create a button to start listening to the microphone
listen_button = tk.Button(root, text="Start Listening", font=("Arial", 14), command=on_listen_button_click)
listen_button.pack(pady=20)

# Create a variable for the result (response from GPT-3)
result_var = tk.StringVar()

# Create a label to display the response from the assistant
result_label = tk.Label(root, textvariable=result_var, wraplength=500, font=("Arial", 12), fg="green")
result_label.pack(pady=20)

# Start the Tkinter event loop
root.mainloop()
