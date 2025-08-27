#!/usr/bin/env python3
import rospy
from nav_msgs.msg import Odometry
import tf
import math
import matplotlib
matplotlib.use('TkAgg')  # or 'Qt5Agg'
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class TurtleBotCompass:
    def __init__(self):
        rospy.init_node('turtlebot_compass', anonymous=True)

        # Subscribe to odometry to get yaw
        self.odom_sub = rospy.Subscriber('/odom', Odometry, self.odom_callback)
        self.yaw = 0.0  # current heading in radians

        # --- Compass Visualization Setup ---
        self.fig, self.ax = plt.subplots()
        self.fig.canvas.manager.set_window_title("TurtleBot Compass")
        self.ax.set_aspect('equal')
        self.ax.set_xlim(-1.2, 1.2)
        self.ax.set_ylim(-1.2, 1.2)
        self.ax.set_axis_off()

        # Draw compass circle
        circle = plt.Circle((0,0), 1, fill=False)
        self.ax.add_artist(circle)

        # Add N,E,S,W labels
        self.ax.text(0, 1.1, "N", ha='center', va='center', fontsize=12, fontweight='bold')
        self.ax.text(1.1, 0, "E", ha='center', va='center', fontsize=12, fontweight='bold')
        self.ax.text(0, -1.1, "S", ha='center', va='center', fontsize=12, fontweight='bold')
        self.ax.text(-1.1, 0, "W", ha='center', va='center', fontsize=12, fontweight='bold')

        # Arrow for heading
        self.arrow = self.ax.quiver(0, 0, 0, 1, angles='xy', scale_units='xy', scale=1, color='#FF4500', width=0.02, headwidth=5, headlength=7, headaxislength=6, zorder=2)
        # Shadow for depth (slightly offset, darker color)
        self.shadow = self.ax.quiver(0, 0, 0, 1, angles='xy', scale_units='xy', scale=1, color='gray', alpha=0.3, width=0.022, headwidth=5, headlength=7, headaxislength=6, zorder=1)

        self.title = self.ax.set_title("Yaw: 0°")

        # Use FuncAnimation to update arrow in the main thread
        self.ani = FuncAnimation(self.fig, self.update_compass, interval=50)

    def odom_callback(self, msg):
        """Get yaw from odometry quaternion"""
        orientation_q = msg.pose.pose.orientation
        orientation_list = [orientation_q.x, orientation_q.y, orientation_q.z, orientation_q.w]
        (_, _, self.yaw) = tf.transformations.euler_from_quaternion(orientation_list)

    def update_compass(self, frame):
        """Update arrow direction"""
        angle = self.yaw - math.pi/2
        dx = -math.cos(angle)
        dy = -math.sin(angle)
        self.arrow.set_UVC(dx, dy)
        yaw_value = round(math.degrees(self.yaw), 1)
        real_yaw_value = round(math.degrees(self.yaw), 1)
        
        yaw_value *= -1 # Start to create 360 degrees
        real_yaw_value *= -1  # Show yaw value in clockwise

        if (yaw_value  >= 0):
            self.title.set_text(f"Yaw: (360°) {yaw_value}° | (±180°) {real_yaw_value}°")
        else:
            yaw_value *= -1
            yaw_value = 360 - yaw_value
            self.title.set_text(f"Yaw (360°) {yaw_value}° | (±180°) {real_yaw_value}°")
        return self.arrow, self.title


    def run(self):
        plt.show()  # Draw compass
        rospy.spin()  # Keep ROS alive

if __name__ == "__main__":
    compass = TurtleBotCompass()
    compass.run()
