import matplotlib.pyplot as plt #библиотека matplotlib, а именно её модуль pyplot
from paho.mqtt import client as mqtt_client
import random
import time

broker = 'broker.emqx.io'
port = 1883
topic = "my_signal_topic"
client_id = f'sub-{random.randint(0,1000)}' #уникальный номер у подписчика

received_values = []

def connect_mqtt():
    def on_connect(client, userdata, flags, reason_code, properties=None):
        if reason_code == 0:
            print("Подписчик: Успешно подключен")
        else:

            print(f"Подписчик: Не удалось подключиться, код ошибки: {reason_code}")
    client = mqtt_client.Client( #Это объект, который будет подключаться к брокеру и уметь получать (и отправлять) сообщения
        client_id=client_id,
        callback_api_version=mqtt_client.CallbackAPIVersion.VERSION2
    )
    client.on_connect = on_connect
    client.connect(broker, port)
    return client

def on_message(client, userdata, msg): #объект, который хранит всё, что пришло: топик и само сообщение
    try:  #попробуй выполнить
        val = float(msg.payload.decode()) #превращает байты в обычную строкy
        received_values.append(val)
        print(f"Получено {val:.4f} (всего {len(received_values)})")
    except Exception as e:
        print(f"Ошибка обработки сообщения: {e}")

def run():
    client = connect_mqtt() #подключается к брокеру и возвращает объект клиента
    client.subscribe(topic) #подписывается, чтобы получать сообщения
    client.on_message = on_message #обработчик
    client.loop_start() #Запускает фоновый поток, который постоянно обрабатывает сетевые события

    # Ждём 2 секунды, чтобы подписка гарантированно оформилась
    time.sleep(2)

    # Ждём, пока не накопится 1000 значений или не пройдёт 10 секунд
    timeout = 60
    start = time.time() # Это момент начала ожидания,начинает ожидать данные
    while len(received_values) < 1000 and (time.time() - start) < timeout:
        time.sleep(0.05) #Пауза нужна, чтобы не нагружать процессор бесконечной быстрой проверкой условий

    client.loop_stop()
    client.disconnect()

    if received_values:
        print(f"Получено точек: {len(received_values)}")
        # Вывод первых 10 значений для контроля
        print("Первые 10 значений:", received_values[:10])

        plt.plot(range(len(received_values)), received_values, 'b-')
        plt.title("Принятый сигнал через MQTT")
        plt.xlabel("Номер точки")
        plt.ylabel("Значение")
        plt.grid(True)
        plt.show()

if __name__ == '__main__':
         run()
