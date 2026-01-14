#hash based message authentication code 
import hmac
import hashlib
def calc_hash(key: str, msg: str):
    b_key = key.encode()
    b_msg = msg.encode()
    hash_value = hmac.new(b_key, b_msg, hashlib.sha256) #Generates hash based on key and message 
    return hash_value.hexdigest()


key = "123456789"
hash1 = calc_hash(key, "Pay me $100")
hash2 = calc_hash(key, "Pay me $1000")
hash3 = calc_hash(key, "Pay me $100")

print(hash1 == hash2)
print(hash1 == hash3) 


#TODO 
def send_message(msg_txt)-> dict:
    hash_value = calc_hash(key, msg_txt) #Generates hash based on key and message
    return {"text": msg_txt, "hash": hash_value} #Returns message and hash as dictionary

def receive_message(msg: dict): #Verifies if message is authentic
    hash_value = calc_hash(key, msg["text"]) #generates hash based on key and message
    if hash_value == msg["hash"]: #Compares generated hash with received hash
        print("Message is authentic") 
    else:
        print("Message is tampered")