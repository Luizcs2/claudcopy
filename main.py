import os
import sys
from google import genai
from dotenv import load_dotenv




def main():
    if len(sys.argv) < 2:
        raise Exception ("Must provide a promt")
        return 1
    user_input = sys.argv[1]

    load_dotenv()
    key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=key)

    response = client.models.generate_content(
        model = 'gemini-2.0-flash-001', contents = user_input
    )
    print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    print("Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response:")
    print(response.text)



if __name__ == "__main__":
    main()
