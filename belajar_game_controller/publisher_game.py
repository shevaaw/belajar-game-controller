import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class GamePublisher(Node):
    def __init__(self):
        super().__init__('game_publisher')
        self.publisher_ = self.create_publisher(String, '/game_state', 10)
        self.get_logger().info('Publisher siap! Ketik state: INITIAL, READY, SET, PLAYING, FINISHED')

    def publish_state(self):
        while rclpy.ok():
            state = input("Masukkan state: ").strip().upper()
            if state in ["INITIAL", "READY", "SET", "PLAYING", "FINISHED"]:
                msg = String()
                msg.data = state
                self.publisher_.publish(msg)
                self.get_logger().info(f"Dikirim: {state}")
            else:
                self.get_logger().warn("Input tidak valid! Coba lagi.")

def main(args=None):
    rclpy.init(args=args)
    node = GamePublisher()
    try:
        node.publish_state()
    except KeyboardInterrupt:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
