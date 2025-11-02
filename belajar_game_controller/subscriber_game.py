import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class GameSubscriber(Node):
    def __init__(self):
        super().__init__('game_subscriber')
        self.subscription = self.create_subscription(
            String,
            '/game_state',
            self.listener_callback,
            10)
        self.subscription

    def listener_callback(self, msg):
        state = msg.data
        if state == "INITIAL":
            print("robot berdiri")
        elif state == "READY":
            print("robot menuju lokasi")
        elif state == "SET":
            print("masuk ke mode soccer")
        elif state == "PLAYING":
            print("play soccer")
        elif state == "FINISHED":
            print("stop")
        else:
            print("state tidak dikenal")

def main(args=None):
    rclpy.init(args=args)
    node = GameSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
