# CICD2Lab7UsingMessageQueueswithRabbitMQ
## Lab 7 — RabbitMQ Observations

### 1. What is the difference between a producer, a queue and a consumer?  
The FastAPI endpoint is the producer because it sends orders to RabbitMQ. orders_queue holds orders waiting to be delivered. The Python worker is the consumer because it receives, processes and acknowledges the orders.

### 2. When the worker was stopped, why did the Ready count increase? 
I submitted two orders while there were zero consumers. The queue showed 2 Ready and 0 Unacked because both orders were waiting for a worker.

### 3. What changed in RabbitMQ Management while the worker was processing a message? 
When RabbitMQ delivered an order, Ready went down and Unacked went up. After the worker finished and sent an acknowledgement (ACK), Unacked went down. My worker output showed both the delivery and collection orders were processed.

### 4. What does HTTP 202 Accepted tell the client, and what does it not guarantee?
In this lab, it tells the client that the API accepted the order and published it to RabbitMQ. It gives no guarantee that the worker has finished or that processing will succeed.

### 5. Why is await useful when a FastAPI endpoint communicates with RabbitMQ? 
The endpoint can pause while connecting to RabbitMQ or waiting for a publish confirmation. FastAPI can handle other requests during that wait.

### 6. What changed when you set prefetch_count=2? Did the worker actually process two orders at the same time? 
With enough orders waiting, RabbitMQ can deliver up to two unacknowledged messages to one worker. The worker still processes one order at a time because its loop finishes the current order before starting the next one.

### 7. With two consumers using prefetch_count=1, what did the Consumers and Unacknowledged counts show? 
The queue showed 2 Consumers. Unacked can reach 2 while both workers are busy, with one unacknowledged message per worker. It drops as workers acknowledge their orders.

### 8. What happened when one worker stopped before acknowledging an order? Why can the same message be delivered twice?  
If the connection closes with an order still unacknowledged, RabbitMQ requeues it and can deliver it to another worker. The order may already have been delivered or partly processed before the connection closed, so the same message can be delivered twice.

### 9. In your own words, what does an event loop do while an async function is awaiting a network operation? 
When an async function waits for a network response, the event loop can run other tasks that are ready. When the response arrives, it lets the waiting function continue.

## Lab 8 – RabbitMQ Fanout and Topic Exchanges

### 1. What is the difference between two consumers sharing one queue and two subscriber queues bound to a fanout exchange?

Two consumers sharing one queue divide the workload between them. With a fanout exchange, each bound queue receives its own copy of every published message.

### 2. When Analytics was stopped, what happened to its Ready count and to Notification processing?

The Analytics Ready count increased to 1 because its message was waiting to be processed. Notification continued processing independently, and the Analytics backlog cleared when its listener restarted.

### 3. What is the difference between order.* and order.#? Give an example that matches one but not the other.

`order.*` matches exactly one additional word, while `order.#` matches zero or more additional words. For example, `order.created.online` matches `order.#` but does not match `order.*`.

### 4. Why did the event_listener.py program work for different queues without new Python code?

The queue name was supplied as a command-line argument using `sys.argv[1]`. This allowed the same listener to consume messages from different queues without modifying the Python code.

### 5. What is a poison message, and why does dead lettering require a configured route?

A poison message repeatedly fails during processing, for example because it contains malformed JSON. RabbitMQ requires a configured dead-letter exchange and a binding to a dead-letter queue to route rejected messages for inspection.

## Evidence

### Fanout Queues
![fanout-queues](fanout-queues.png)

### Topic Bindings
![Topic Bindings](topic-bindings.png)

### NOTE: 
Due to HTTP 405 errors encountered in RabbitMQ Management through GitHub Codespaces, the topic bindings were verified using the RabbitMQ command-line interface instead.