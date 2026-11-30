from Robot import Robot
import Robot_config
from pybricks.tools import wait
 
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# To make the robot move forward, you can use Actions.forward(distance).
# To make the robot move backward, you can use Actions.backward(distance).
# To make the robot turn left, you can use Actions.left(angle).
# To make the robot turn right, you can use Actions.right(angle).
# To run the arms, use Actions.SetLeftArm(position) and Actions.SetRightArm(position).
# To reset an arm to the starting position, use Actions.LeftDefault() for the left arm and Actions.RightDefault() for the right arm.
# The arms can also be moved to preset positions using Actions.LeftUp() (left arm to the position set as Actions.leftArmUpPos), Actions.RightUp() (right arm to the position set as Actions.rightArmUpPos), Actions.LeftDown() (left arm to the position set as Actions.leftArmDownPos), and Actions.RightDown() (right arm to the position set as Actions.rightArmDownPos).
# To access the robot's peripherals directly, use Actions.robot or robot.
# Running this file will execute the run directly.
# To access all runs with Actions selector on the robot, run Main.py.
# To access robot functions while not in this function, pass Actions.robot, robot, or Actions into the other function.
# Call Actions.robot.Base.use_gyro(True) to turn the gyro on and Actions.robot.Base.use_gyro(False) to turn it off.
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 
def run_arm_angle(arm, speed: int, delta_degrees: int, wait: bool = True):
    """Move an arm by a relative angle with a reliable fallback implementation."""
    if arm is None:
        raise ValueError("Cannot move a missing arm.")

    # Prefer the native API when it exists.
    if hasattr(arm, "run_angle"):
        try:
            arm.run_angle(speed, delta_degrees, wait=wait)
            return
        except TypeError:
            pass

    # Fallback for mock/abstract implementations without a real run_angle method.
    if hasattr(arm, "angle"):
        current_angle = arm.angle()
        target_angle = current_angle + delta_degrees
        arm.run_target(speed, target_angle, wait=wait)
        return

    raise AttributeError("The arm does not support relative angle movements.")


def runMain(robot: Robot):
    Actions = robot.QuickFunctions
   
    # Configure the robot to go slower (Adjust numbers as needed)
    # settings(straight_speed, straight_acceleration, turn_rate, turn_acceleration)
    # Pybricks default straight_speed is usually around 400-500 mm/s.
    #Change the straigth_speed

    # Lifting old tree stump
    robot.Base.settings(
        straight_speed=560,         # Slower linear speed (mm/s)
        straight_acceleration=200,  # Slower acceleration (mm/s²)
    )
    robot.SecondArm.reset_angle(0)
    robot.SecondArm.run_angle(500, 50)
    Actions.forward(825)
    Actions.right(98)
    robot.SecondArm.run_angle(500, -50)
    Actions.forward(260)
    robot.SecondArm.run_angle(800, 80)
    Actions.backward(260)
    Actions.left(98)
    Actions.backward(825)
    # robot.SecondArm.reset_angle(0)    
    # robot.SecondArm.run_angle(800, 30)
    # robot.SecondArm.run_target(500, 30)
    # Actions.forward(300)
    # robot.SecondArm.run_angle(500, -5)
if __name__ == "__main__":
    runMain(Robot_config.prepare_robot_object())
 
 