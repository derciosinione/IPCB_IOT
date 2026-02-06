import json
import network
from umqtt.simple import MQTTClient

import time
from machine import ADC, Pin

ssid = 'IdC'
password = '12345678'

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
if not wlan.isconnected():
    print('connecting to network...')
    wlan.connect(ssid, password)
    while not wlan.isconnected():
        pass
print('network config:', wlan.ipconfig('addr4'))

id = '20220103'
client_name = id + 'soilmoisturesensor_client'
client_telemetry_topic = id + '/telemetry'

mqtt_client = MQTTClient(client_name, 'test.mosquitto.org')
mqtt_client.connect()
print('MQTT connected!')


adc = ADC(7, atten=ADC.ATTN_11DB)
relay = Pin(15, Pin.OUT)

while True:
    soil_moisture = adc.read()
    print("Soil moisture:", soil_moisture)

    if soil_moisture > 2047:
        print("Soil Moisture is too low, turning relay on (LED off).")
        relay.on()
    else:
        print("Soil Moisture is ok, turning relay off (LED on).")
        relay.off()
        
    temp = soil_moisture
    telemetry = json.dumps({'soil_moisture' : temp})
  
    print('Sending telemetry:', telemetry)

    mqtt_client.publish(client_telemetry_topic, telemetry)
    
    time.sleep(2)
