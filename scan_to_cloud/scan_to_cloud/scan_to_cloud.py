import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan, PointCloud2

class ScanToCloudNode(Node):
    def __init__(self):
        super().__init__('scan_to_cloud')
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )
        self.publisher = self.create_publisher(PointCloud2, '/input_cloud', 10)
        self.get_logger().info("scan_to_cloud node started")

    def scan_callback(self, msg: LaserScan):
        # TODO: convert LaserScan -> PointCloud2
        cloud_msg = PointCloud2()
        self.publisher.publish(cloud_msg)

def main(args=None):
    rclpy.init(args=args)
    node = ScanToCloudNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
