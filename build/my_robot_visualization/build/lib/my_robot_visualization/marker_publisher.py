import rclpy
from rclpy.node import Node
from visualization_msgs.msg import Marker
from ament_index_python.packages import get_package_share_directory
import os

class MeshMarkerPublisher(Node):
    def __init__(self):
        super().__init__('mesh_marker_publisher')
        self.publisher = self.create_publisher(Marker, 'visualization_marker', 10)

        # Публикуем раз в секунду (постоянно, чтобы Marker не исчезал)
        timer_period = 1.0
        self.timer = self.create_timer(timer_period, self.publish_marker)

        # Получаем абсолютный путь к файлу меша
        pkg_share = get_package_share_directory('my_robot_visualization')
        # Замени 'robot.stl' на имя твоего файла
        mesh_file = os.path.join(pkg_share, 'meshes', 'robot.stl')
        self.mesh_resource = 'file://' + mesh_file
        self.get_logger().info(f'Using mesh: {self.mesh_resource}')

    def publish_marker(self):
        marker = Marker()
        marker.header.frame_id = 'base_link'   # система координат (можно создать свою)
        marker.header.stamp = self.get_clock().now().to_msg()
        marker.ns = 'robot_model'
        marker.id = 0
        marker.type = Marker.MESH_RESOURCE
        marker.action = Marker.ADD

        marker.mesh_resource = self.mesh_resource
        # Если OBJ содержит встроенные материалы, раскомментируй следующую строку
        # marker.mesh_use_embedded_materials = True

        # Поза меша (можно подправить под свою модель)
        marker.pose.position.x = 0.0
        marker.pose.position.y = 0.0
        marker.pose.position.z = 0.0
        marker.pose.orientation.x = 0.0
        marker.pose.orientation.y = 0.0
        marker.pose.orientation.z = 0.0
        marker.pose.orientation.w = 1.0

        # Масштаб (1.0 = оригинальный размер)
        marker.scale.x = 1.0
        marker.scale.y = 1.0
        marker.scale.z = 1.0

        # Цвет запасной (если нет материалов). Белый полупрозрачный
        marker.color.r = 0.8
        marker.color.g = 0.8
        marker.color.b = 0.8
        marker.color.a = 1.0

        self.publisher.publish(marker)

def main(args=None):
    rclpy.init(args=args)
    node = MeshMarkerPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()