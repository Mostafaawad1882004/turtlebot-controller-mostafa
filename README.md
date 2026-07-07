# TurtleBot3 Controller & Monitor (ROS 2 Python)

This repository contains a ROS 2 package designed to control a TurtleBot3 using keyboard inputs and monitor its velocity telemetry in real-time.

## Package Architecture
- **turtlebot_controller**: A Publisher node that reads keyboard inputs (`W`, `A`, `S`, `D`, `Q`) and publishes `geometry_msgs/msg/Twist` messages to the `/cmd_vel` topic.
- **turtlebot_monitor**: A Subscriber node that listens to the `/cmd_vel` topic and prints the linear and angular speeds.

---

## 1. Linux Commands Used
* `mkdir -p ~/workspaces/turtlebot_project/src`: Creates the project directory workspace along with the `src` folder.
* `cd ~/workspaces/turtlebot_project`: Changes the current terminal directory to the project root.
* `touch <filename>`: Creates empty code files.
* `chmod +x <filename>`: Grants execution permissions to Python scripts.
* `echo -e "build/\ninstall/\nlog/" > .gitignore`: Generates a gitignore file to hide auto-generated build workspaces.

---

## 2. ROS 2 Commands Used
* `ros2 pkg create --build-type ament_python turtlebot_controller_mostafa --dependencies rclpy geometry_msgs`: Automatically sets up a ROS 2 Python package with necessary dependencies.
* `colcon build`: Compiles and builds the ROS 2 workspace package cleanly.
* `source install/setup.bash`: Overlays the built workspace setup environment onto the active terminal session.
* `ros2 run turtlebot_controller_mostafa turtlebot_monitor`: Launches the active subscriber node to display telemetry values.
* `ros2 run turtlebot_controller_mostafa turtlebot_controller`: Launches the teleop keyboard publisher node to stream velocity commands.

---

## 3. How to Test and Run the Nodes

### Step 1: Build the Workspace
Open a terminal and run:
```bash
cd ~/workspaces/turtlebot_project
colcon build
source install/setup.bash
Step 2: Run the Monitor Node (Subscriber)
In the first terminal tab, run:

Bash
ros2 run turtlebot_controller_mostafa turtlebot_monitor
Step 3: Run the Controller Node (Publisher)
Open a second terminal tab, source the environment, and run:

Bash
source ~/workspaces/turtlebot_project/install/setup.bash
ros2 run turtlebot_controller_mostafa turtlebot_controller
4. Expected Output & Project Demo
When focusing on the Controller terminal and pressing W, A, S, D, the terminal outputs logging commands (e.g., Command: Moving Forward).

The Monitor node dynamically prints incoming velocity configurations via telemetry layout:

Plaintext
--- [TurtleBot Telemetry] ---
  Linear Velocity (X)  : 0.2 m/s
  Angular Velocity (Z) : 0.0 rad/s
-----------------------------