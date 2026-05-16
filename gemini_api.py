"""
Install the Google AI Python SDK

$ pip install google-generativeai

See the getting started guide for more information:
https://ai.google.dev/gemini-api/docs/get-started/python
"""

import os

import google.generativeai as genai

genai.configure(api_key="AIzaSyAFpJWl_jQ7GUPdJym0dKxIvFj4_SdYEzQ")

# Create the model
# See https://ai.google.dev/api/python/google/generativeai/GenerativeModel
generation_config = {
  "temperature": 1,
  "top_p": 0.95,
  "top_k": 64,
  "max_output_tokens": 1000,
  "response_mime_type": "text/plain",
}

model = genai.GenerativeModel(
  model_name="gemini-1.5-flash",
  generation_config=generation_config,
  # safety_settings = Adjust safety settings
  # See https://ai.google.dev/gemini-api/docs/safety-settings
  system_instruction="remember all this when asked question you will answer from this data.\n"
                     "be concise only answer in max 5 words, average of 2 words, min of 1 word\n, "
                     "if it is a multi option question only give the index number of the answer",
)

chat_session = model.start_chat(
  history=[
    {
      "role": "user",
      "parts": [
        r'''{\n  \"name\": \"Owais Bhat\",\n  \"title\": \"React Native Developer\",\n  \"contact\": {\n    \"phone\": \"+91 90703 45370\",\n    \"email\": \"owais.bhat2612@gmail.com\",\n    \"github\": \"github.com/Owais-Bhat\",\n    \"linkedin\": \"linkedin.com/in/owais-bhat-45865217b\",\n    \"location\": \"Srinagar, Jammu & Kashmir\"\n  },\n  \"about\": \"React Native Developer with 1.5+ years of experience designing, developing, and maintaining cross-platform mobile applications for Android and iOS using React Native and Expo. Strong expertise in Redux Toolkit, REST API integration, Firebase services, and performance optimization. Proven ability to improve application load time by 30%, implement scalable architectures, and collaborate effectively with cross-functional teams to deliver production-ready applications.\",\n  \"skills\": {\n    \"tools_platforms\": [\"Git\", \"GitHub\", \"VS Code\", \"Android Studio\", \"Xcode\", \"Postman\", \"EAS Build\"],\n    \"mobile_development\": [\"React Native\", \"Expo\", \"Android\", \"iOS\"],\n    \"navigation_ui\": [\"React Navigation\", \"Material UI\", \"Bootstrap\", \"Responsive UI Design\", \"Expo Router\"],\n    \"state_management\": [\"Redux Toolkit\", \"Redux\", \"React Context API\"],\n    \"programming_languages\": [\"JavaScript (ES6+)\", \"TypeScript\", \"HTML5\", \"CSS3\"],\n    \"apis_backend\": [\"REST APIs\", \"Firebase Authentication\", \"Firestore\", \"Realtime Database\"]\n  },\n  \"education\": [\n    {\n      \"degree\": \"Bachelor of Computer Applications (BCA)\",\n      \"institution\": \"Cluster University, Srinagar, J&K\",\n      \"startDate\": \"2019\",\n      \"endDate\": \"2022\"\n    }\n  ],\n  \"experience\": [\n    {\n      \"company\": \"Kognics (Jaipur)\",\n      \"position\": \"React Native Developer\",\n      \"startDate\": \"Dec 2024\",\n      \"endDate\": \"Nov 2025\",\n      \"responsibilities\": [\n        \"Developed and maintained a Learning Management System (LMS) mobile application used by 1,000+ users.\",\n        \"Implemented course browsing, enrollment, and progress tracking features, improving user engagement by 25%.\",\n        \"Designed reusable and scalable React Native components, reducing future development time by 20%.\",\n        \"Managed global application state using Redux Toolkit, ensuring predictable and efficient state updates.\",\n        \"Integrated REST APIs and Firebase Authentication to enable secure login and real-time data synchronization.\",\n        \"Collaborated with designers, QA engineers, and backend developers to deliver stable releases across Android and iOS\"\n      ]\n    },\n    {\n      \"company\": \"VeeAar Softtech Solutions (Delhi)\",\n      \"position\": \"React Native Developer\",\n      \"startDate\": \"Jun 2024\",\n      \"endDate\": \"Oct 2024\",\n      \"responsibilities\": [\n        \"Built a cross-platform NGO Fundraising mobile application supporting donations and grievance management.\",\n        \"Optimized application performance by implementing lazy loading and FlatList optimizations, reducing initial load time by 30%.\",\n        \"Integrated Mapbox for location-based services, enabling users to discover nearby NGO centers.\",\n        \"Implemented real-time chat functionality using Firebase, increasing user interaction by 40%.\",\n        \"Added push notifications to improve user engagement and communication reliability.\"\n      ]\n    }\n  ]\n}''',
      ],
    },
    {
      "role": "model",
      "parts": [
        "This is a well-structured JSON object representing a resume. It contains a wealth of information about a person named John Doe, covering:\n\n**Personal Details:**\n\n* Full Name\n* Last Name\n* Email\n* LinkedIn Profile\n* Mobile Number\n\n**Education:**\n\n* Details of two degrees, including:\n    * Institution\n    * Location\n    * Degree Name\n    * GPA\n    * Start Date\n    * End Date\n\n**Skills:**\n\n* Categorized into:\n    * Languages\n    * Frameworks\n    * Tools\n    * Platforms\n    * Soft Skills\n\n**Work Experience:**\n\n* One entry with:\n    * Position\n    * Company\n    * Start Date\n    * End Date\n    * Responsibilities (list of bullet points)\n    * Tech Experience (duration of specific skills used)\n    * Joining Date\n    * Notice Period\n\n**Projects:**\n\n* Two entries with:\n    * Name\n    * Type (Personal/Academic)\n    * Start Date\n    * End Date\n    * Description (list of bullet points)\n    * Tech Experience (duration of specific skills used)\n\n**Certifications:**\n\n* Two entries with:\n    * Name\n    * Date\n\n**Additional Information:**\n\n* List of bullet points providing additional insights.\n\n**Strengths of this JSON:**\n\n* **Well-organized:** Data is grouped logically and clearly.\n* **Structured:** Consistent use of key-value pairs and arrays for easy parsing.\n* **Comprehensive:** Covers important resume sections.\n* **Detailed:** Provides sufficient information about each item.\n\n**Possible Enhancements:**\n\n* **Job Descriptions:**  Add more details to the \"responsibilities\" section, highlighting achievements and quantifiable results.\n* **Project Links:** Include links to live projects or repositories on platforms like GitHub.\n* **",
      ],
    },
    {
      "role": "user",
      "parts": [
        "remember all this when asked question you will answer from this data.\nyou will answer using this data min 1 word, average 3 words , and max 5 words",
      ],
    },
    {
      "role": "model",
      "parts": [
        "Understood. I will use the provided JSON data to answer your questions. I will aim for a minimum of one word, an average of three words, and a maximum of five words in my responses. \n",
      ],
    },
  ]
)


def bard_flash_response(question) -> str:
    try:
      response = chat_session.send_message(question)
      return response.text
    except Exception as e:
      print(f"An error occurred: {e}")
      return 0

