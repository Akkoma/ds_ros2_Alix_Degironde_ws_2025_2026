import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from geometry_msgs.msg import Twist
from distance_msg.action import Square

class Square(Node):
        
    def __init__(self):  
        super().__init__('long_nav_task')

        self._action_server = ActionServer(
            self,
            Square,
            'square',
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback,
            execute_callback=self.execute_callback,
        )
        self.cmd_vel_pub = self.create_publisher(Twist, '/control', 10)

    def goal_callback(self, goal_request):
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        # Définition des étapes : (linear_y, angular_z, durée)
        steps = [
            [2.0, 0.0,],   # Étape 1 : Avancer
            [0.0, 1.0],  # Étape 2 : Rotation
        ]

        try:
            for i in range(4):
                for step in steps:
                    twist = Twist()
                    twist.linear.x = step[0]
                    twist.angular.z = step[1]
                    self.cmd_vel_pub.publish(twist)
                self._publish_feedback(goal_handle, i)

            self._send_stop_command()

            result = Square.Result()
            result.success = True
            goal_handle.succeed()
            return result

        except Exception as e:
            self.get_logger().error(f"Erreur Square: {e}")
            self._send_stop_command()

            result = Square.Result()
            result.success = False
            result.message = f"Erreur: {str(e)}"
            goal_handle.abort()
            return result

    def _publish_feedback(self, goal_handle, current_step):
        """Publie le feedback de progression."""
        feedback_msg = Square.Feedback()
        feedback_msg.current_cote = current_step
        goal_handle.publish_feedback(feedback_msg)

    def _cancel_sequence(self, goal_handle):
        """Annule la séquence et retourne le résultat approprié."""
        self._send_stop_command()
        goal_handle.canceled()

        result = Square.Result()
        result.success = False
        result.message = "Séquence annulée"
        return result

def main(args=None):
    rclpy.init(args=args)
    long_nav_task = Square()
    rclpy.spin(long_nav_task)


if __name__ == '__main__':
    main()