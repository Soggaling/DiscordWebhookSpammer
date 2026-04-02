import requests
import time

def send_webhook_message(webhook_url, message):
    data = {
        "content": message
    }
    response = requests.post(webhook_url, json=data)
    if response.status_code == 204:
        print("message sent successfully")
    else:
        print(f"imagine your message failing but heres your error code: {response.status_code}")

def main():
    webhook_url = input("Enter the webhook URL to spam: ")

    messages = []
    more_data = 'yes'

    while more_data.lower() == 'yes':
        message_type = input("What type of content do you want to spam? (message/link/file): ").strip().lower()

        if message_type == 'message':
            message = input("Enter the message to spam: ")
            messages.append(message)
        elif message_type == 'link':
            link = input("Enter the link to spam: ")
            messages.append(link)
        elif message_type == 'file':
            file_path = input("Enter the path to the file to spam: ")
            with open(file_path, 'r') as file:
                file_content = file.read()
                messages.append(file_content)
        else:
            print("Invalid content type. Please choose 'message', 'link', or 'file'.")
            continue

        more_data = input("Do you want to add more data? (yes/no): ").strip().lower()

    delay = 0.5 # so ts dont get blocked by discord or sum
    while True:
        for message in messages:
            send_webhook_message(webhook_url, message)
            time.sleep(delay)

if __name__ == "__main__":
    main()
