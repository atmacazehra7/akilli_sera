import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int32

class Sulama(Node):
    def __init__(self):
        super().__init__("sulama_sistemi")  # Düğüme ROS 2 ağındaki benzersiz adını verir
        self.create_subscription(Int32, "toprak_nemi", self.kontrol, 10)  # 'toprak_nemi' konusunu dinler

    def kontrol(self, msg):
        if msg.data < 30:
            self.get_logger().warn(f"Nem dusuk (%{msg.data})! Sulama baslatildi.")  # Nem %30 altındaysa sarı uyarıyla sulamayı açar
        else:
            self.get_logger().info(f"Nem normal (%{msg.data}). Beklemede.")  # Nem yeterliyse normal bilgi basar

def main():
    rclpy.init()  # ROS 2 iletişimini başlatır
    rclpy.spin(Sulama())  # Düğümü sürekli dinlemede tutar
    rclpy.shutdown()  # Kapatılırken sistemi temizler
