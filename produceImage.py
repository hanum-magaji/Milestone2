from google.cloud import pubsub_v1
import glob
import base64
import os

# Setup Credentials
files = glob.glob("*.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = files[0]

project_id = "projectmilestone-486607"
topic_name = "Image2Redis"


publisher_options = pubsub_v1.types.PublisherOptions(enable_message_ordering=True)
publisher = pubsub_v1.PublisherClient(publisher_options=publisher_options)
topic_path = publisher.topic_path(project_id, topic_name)


print("Reading ontarioTech.jpg...")
with open("ontarioTech.jpg", "rb") as f:
    value = base64.b64encode(f.read()) 

key = "image" #


try:    
    future = publisher.publish(topic_path, value, ordering_key=key)
    future.result()    
    print("Image published successfully.")
except Exception as e: 
    print(f"Failed to publish: {e}")