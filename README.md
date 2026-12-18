# ME450 Embedded Systems Homework 3
Author: Karissa Barbu

Simulates a differential-drive robot in Gazebo and connects it to ROS. A flip node commands the wheels to make the robot flip-over continuously.

## Quickstart
1. Use `ros2 launch diff_drive ddrive.launch.xml` to start gazebo and the robot simulation in rviz
2. Use `ros2 launch diff_drive ddrive_rviz.launch.xml` to start only the robot simulation in rviz. `view_only` is an argument and can be set to `true`(default is `false`) and controls if the joint_state_publisher_gui is active.
3. Here is a video of the robot when flipping

   https://github.com/user-attachments/assets/a7629c7a-f755-43cd-8389-9e88746e0c77

4. Here is a screenshot of the robot in rviz

   <img width="404" height="270" alt="Image" src="https://github.com/user-attachments/assets/ecf1232d-543b-4201-b15b-ffbb23f90f81" />
