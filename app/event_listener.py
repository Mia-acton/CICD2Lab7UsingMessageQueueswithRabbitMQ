import asyncio
import os
import sys
import aio_pika
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Retrieve the RabbitMQ connection URL
RABBIT_URL = os.getenv("RABBIT_URL")

# Read the queue name from the terminal argument
# Default to lab8.notify if no argument is supplied
QUEUE_NAME = sys.argv[1] if len(sys.argv) > 1 else "lab8.notify"


async def main():

    # Establish a connection to RabbitMQ
    connection = await aio_pika.connect_robust(RABBIT_URL)

    # Automatically close the connection when finished
    async with connection:

        # Create a communication channel
        channel = await connection.channel()

        # Declare or connect to the existing durable queue
        queue = await channel.declare_queue(QUEUE_NAME, durable=True)

        print(f"Listening to {QUEUE_NAME}...")

        # Continuously listen for incoming messages
        async with queue.iterator() as messages:

            # Process each message received
            async for message in messages:

                # Automatically acknowledge successful processing
                async with message.process():

                    # Print the routing key and decoded message
                    print(message.routing_key, message.body.decode())


# Start the asynchronous event loop
if __name__ == "__main__":
    asyncio.run(main())