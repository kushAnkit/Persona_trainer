import openai
import logging 
import time
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
client = openai.OpenAI()
model= "gpt-3.5-turbo"

# == Create assistant ==

# assistant = client.beta.assistants.create(
#     name="Personal Trainer Assistant",
#     instructions="You are a personal trainer assistant helping users with workout plans and nutrition advice.",
#     model=model
# )

# print(f"Assistant created with ID: {assistant.id}")
# == Create Thread ==
# thread = client.beta.threads.create()

# print(f"Thread created with ID: {thread.id}")



assistant_id = "asst_Q1VhzQeXMKivkmrMZYsrz9cR"
thread_id = "thread_xbwsJJt75JqdRU9LS9D8CYtl"


message = "What are some good exercises for building upper body strength?"
response = client.beta.threads.messages.create(
    thread_id=thread_id,
    role="user",
    content=message
)


# == run the message

run = client.beta.threads.runs.create(
    thread_id=thread_id,
    assistant_id=assistant_id,
    instructions="please address the user as shahrukh khan and with humour"
)

def wait_for_run_completion(client, thread_id, run_id, sleep_interval=5):
    """

    Waits for a run to complete and prints the elapsed time.:param client: The OpenAI client object.
    :param thread_id: The ID of the thread.
    :param run_id: The ID of the run.
    :param sleep_interval: Time in seconds to wait between checks.
    """
    while True:
        try:
            run = client.beta.threads.runs.retrieve(thread_id=thread_id, run_id=run_id)
            if run.completed_at:
                elapsed_time = run.completed_at - run.created_at
                formatted_elapsed_time = time.strftime(
                    "%H:%M:%S", time.gmtime(elapsed_time)
                )
                print(f"Run completed in {formatted_elapsed_time}")
                logging.info(f"Run completed in {formatted_elapsed_time}")
                # Get messages here once Run is completed!
                messages = client.beta.threads.messages.list(thread_id=thread_id)
                last_message = messages.data[0]
                response = last_message.content[0].text.value
                print(f"Assistant Response: {response}")
                break
        except Exception as e:
            logging.error(f"An error occurred while retrieving the run: {e}")
            break
        logging.info("Waiting for run to complete...")
        time.sleep(sleep_interval)


# === Run ===
wait_for_run_completion(client=client, thread_id=thread_id, run_id=run.id)

# ==== Steps --- Logs ==
run_steps = client.beta.threads.runs.steps.list(thread_id=thread_id, run_id=run.id)
print(f"Steps---> {run_steps.data[0]}")

