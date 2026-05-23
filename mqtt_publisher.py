import csv
import time
import random
from paho.mqtt import client as mqtt_client  #импортирует из библиотеки paho.mqtt подмодуль client

broker = 'broker.emqx.io' #публичный брокер для тестов(не требует регистрации)
port = 1883    #стандартный порт для MQTT
topic = "my_signal_topic" #это адес,куда кладем сообщение
client_id = f'python-mqtt-publisher-{random.randint(0, 1000)}'

# --- Основная логика публикации ---
def publish(client):
    with open('signal.csv', 'r') as csvfile:
        reader = csv.DictReader(csvfile) # умеет читать CSV-файл построчно и превращать каждую строку в словарь
        for row in reader: #перебирает все строки файла
            time_val = float(row['Time'])
            value = float(row['Value'])
            result = client.publish(topic, payload=str(value)) #отправлям сообщение по адресу, кортеж: код результата и номер сообщения
            status = result[0]
            if status == 0:
                print(f"Издатель: Отправлено {value} в топик {topic} в момент времени {time_val:.4f} с")
            else:
                print(f"Издатель: Не удалось отправить сообщение в топик {topic}")
            time.sleep(1.0 / 1000) #паузу в 1 миллисекунду перед отправкой следующего значения

def run():

    def on_connect(client, userdata, flags, reason_code, properties=None):
        if reason_code == 0:
            print("Издатель: Успешно подключен к MQTT брокеру!")
        else:
            print(f"Издатель: Не удалось подключиться, код ошибки: {reason_code}")

    client = mqtt_client.Client( #объект, который умеет подключаться к брокеру, отправлять и получать сообщения
        client_id=client_id,
        callback_api_version=mqtt_client.CallbackAPIVersion.VERSION2 #указывает библиотеке, какую версию API использовать для функций обратного вызова
    )
    client.on_connect = on_connect
    client.connect(broker, port) #Передаёт интернет-адрес брокера и номер «двери», через которую заходят. Этот метод инициирует подключение к брокеру

    client.loop_start() #обрабатывает сетевые сообщения, запустить сетевой цикл, фоновый поток
    publish(client) #читает CSV-файл и отправляет все значения сигнала в топик
    client.loop_stop() #завершает работу клиента после отправки всех сообщений
    client.disconnect() #Отключает клиента от брокера

if __name__ == '__main__':
    run()