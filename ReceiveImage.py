import redis
import base64


redis_ip = "34.130.129.69" 

try:
    # Connect to Redis
    r = redis.Redis(host=redis_ip, port=6379, db=0, password='sofe4630u')

    # Fetch Data
    print(f"Connecting to Redis at {redis_ip}...")
    value = r.get('image')

    if value:
        # Decode and Save
        decoded_value = base64.b64decode(value)
        with open("./received.jpg", "wb") as f:
            f.write(decoded_value)
        print('Success! Image saved as received.jpg')
    else:
        print("No image found in Redis with key 'image'.")

except Exception as e:
    print(f"Error: {e}")