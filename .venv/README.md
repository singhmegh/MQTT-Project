# Scitech Industries Iot & Edge Computing Intern 
## Objective: Simulate a simple Iot Pipeline using Pyton , similar to how our Scitech Edge Device handles real_time data.
steps: 

1.) Install paho-mqtt: 
    `pip install paho-mqtt`
   
2.) Start an MQTT broker (test.mosquitto.org).

3.) Run: `iot_pipeline.py`

4.) Data is stored in sensor_data.json

## Assumptions
- Using test.mosquitto.org
- Script simulates temperature & energy usage.

## Libraries
- paho-mqtt
- json
- random
- datetime
- time

## About MQTT
- MQTT is a lightweight protocol used for IoT communication,
- A broker is like a Post office where messages are sent and delivered. 
- This script will send("Publish")sensor readings to the broker.

## Flow charts of this project 
- Sensor(Simulated) 
- Publish data 
- MQTT Broker 
- Subcribe & Receive 
- Save in JSON
