import os 
from dotenv import load_dotenv

load_dotenv()

def main():
 secret = os.getenv("APP_SECRET")
 
 if secret:
  print(f"Secret loaded securely: {secret[:3]}***")  #this prints out the secret
 else:
  print("No secret found") #marca
if __name__ == "__main__":
 main()