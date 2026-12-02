import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int32

class NemSensor(Node):
    def __init__(self):
        super().__init__("toprak_sensoru")  # Düğüme ROS 2 ağındaki benzersiz adını verir
        self.pub = self.create_publisher(Int32, "toprak_nemi", 10)  # 'toprak_nemi' konusuna sayı yayımlar
        self.nem = 50  # Başlangıç nem oranını %50 ayarlar
        self.create_timer(1.5, self.yayinla)  # Her 1.5 saniyede bir nem verisi gönderir

    def yayinla(self):
        msg = Int32()
        msg.data = self.nem
        self.pub.publish(msg)  # Nem değerini ağa yollar
        self.get_logger().info(f"Toprak Nemi: %{self.nem}")  # Terminale bilgi basar
        self.nem = 50 if self.nem <= 20 else self.nem - 10  # Her turda nemi %10 azaltır, %20 olunca başa sarar

def main():
    rclpy.init()  # ROS 2 iletişimini başlatır
    rclpy.spin(NemSensor())  # Düğümü sürekli aktif tutar
    rclpy.shutdown()  # Kapatılırken sistemi temizler
