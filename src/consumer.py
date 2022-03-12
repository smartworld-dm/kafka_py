import utils.session
from kafka import KafkaConsumer

import utils.transport
consumer = KafkaConsumer('foobar', group_id='foobar')

for msg in consumer:
	print (f'Received - {msg.value}')
