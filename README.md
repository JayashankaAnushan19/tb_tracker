# TurtleBot3 Compass Tracker

A lightweight ROS library to visualize the <b>real-time heading of TurtleBot3</b> in a compass-style plot.
Works with <b>ROS1 (Noetic)</b> and can also be used with <b>ROS2</b> with minor adjustments.

This library subscribes to ```/odom``` to get the robot’s yaw and displays a live compass showing which direction the TurtleBot is facing.

## Features
- Live compass view showing the TurtleBot3 heading.
- North-up orientation: yaw = 0 points North.
- Works with any ROS project using TurtleBot3.
- Minimal dependencies and easy integration.

## Installation
1. ROS & TurtleBot3 Dependencies (Ubuntu + ROS Noetic)
```
sudo apt-get update
sudo apt-get install ros-noetic-turtlebot3-bringup
sudo apt-get install ros-noetic-turtlebot3-gazebo
```

2. Setup ROS environment
```
source /opt/ros/noetic/setup.bash
source ~/ros/catkin_ws/devel/setup.bash
export TURTLEBOT3_MODEL=burger
source ~/.bashrc
```

3. Launch TurtleBot3 Gazebo simulation
```
export TURTLEBOT3_MODEL=burger
roslaunch turtlebot3_gazebo turtlebot3_world.launch
roslaunch turtlebot3_teleop turtlebot3_teleop_key.launch
```

4. Install Python dependencies
Create a ```requirements.txt``` file with the following contents:
```
matplotlib
numpy
```

Then install them:
```
pip3 install -r requirements.txt
```

## Usage
1. Navigate to your ROS workspace containing the library:
```
cd ~/ros/catkin_ws/src/tb_tracker/scripts
```

2. Run the compass script:
```
rosrun tb_tracker tb_tracker.py
```
or can use launch file:
```
roslaunch tb_tracker tb_compass.launch
```

3. A live compass window will appear showing the TurtleBot3 heading:
- Red arrow points in the robot’s forward direction.
- North (Y+) is considered yaw = 0.
- Arrow rotates as the TurtleBot moves and turns.


## Integration into other projects

To use this library in any ROS project:

1. Make sure the script is in your ROS package’s ```scripts/``` folder and is executable:
```
chmod +x tb_tracker.py
```
2. Import or run the script alongside your project:
- Launch your TurtleBot3 simulation or real robot.
- Launch teleop if needed.
- Run the compass script to visualize the robot’s orientation relative to the display.

>This library is <b>non-intrusive</b>: it only subscribes to ```/odom``` and does not affect robot control.

## Notes
- Tested on <b>ROS Noetic / Ubuntu 20.04</b>, but compatible with ROS2 with minor topic name adjustments.
- Requires a GUI environment to display the matplotlib compass window. If running headless (SSH without X forwarding), consider using ```rqt_plot``` or saving frames instead.

<br>

## Demostration
[![Video Demo](Demo/Cover.jpg)](Demo/TB_TRACKER.mp4)


<br><br><br>
---
**- Jayashanka Anushan**  
Robotics Engineer | Embedded Systems Developer | AI & Automation Enthusiast

🔗 Connect with me:  
[💼 LinkedIn](https://www.linkedin.com/in/jayashankaanushan)  | [📝 Medium Blog](https://medium.com/@jayasankaanushan199)  | [🌐 Portfolio Website](https://sites.google.com/view/jayashanka-anushan/home) | [💻 GitHub](https://github.com/JayashankaAnushan19)   | 
[📧 Email](mailto:jayasankaanushan199@gmail.com) 

---