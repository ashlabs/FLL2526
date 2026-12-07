from Robot import Robot
import Robot_config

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

def runMain(robot: Robot):
	robot.reset()
	Actions = robot.QuickFunctions

	if robot.Base is not None:
		robot.Base.use_gyro(True)

	robot.setSpeed(750)

	# Launched with: corner jig
	Actions.forward(235)

	# Start of root mission
	Actions.left(45)

	Actions.forward(685)

	if robot.MainArm is not None and robot.SecondArm is not None:
		robot.MainArm.run_target(robot.getArmSpeed() * 5, 100, wait=False)
		robot.SecondArm.run_target(robot.getArmSpeed() * 5, 100, wait=True)

		Actions.backward(100)

		robot.MainArm.run_target(robot.getArmSpeed() * 3, 15, wait=False)
		robot.SecondArm.run_target(robot.getArmSpeed() * 3, 15, wait=True)

		Actions.forward(85)

		robot.MainArm.run_target(robot.getArmSpeed() * 5, 90, wait=False)
		robot.SecondArm.run_target(robot.getArmSpeed() * 5, 90, wait=True)

	# if robot.MainArm is not None and robot.SecondArm is not None:
	
	# 	Actions.backward(100)
		
	# 	robot.MainArm.run_target(robot.getArmSpeed() * 3, 15, wait=False)
	# 	robot.SecondArm.run_target(robot.getArmSpeed() * 3, 15, wait=True)
	
	# 	Actions.forward(85)
	
	# 	robot.MainArm.run_target(robot.getArmSpeed() * 5, 90, wait=False)
	# 	robot.SecondArm.run_target(robot.getArmSpeed() * 5, 90, wait=True)


	Actions.backward(680)

	Actions.right(45)

	Actions.backward(220)

	robot.reset()

if __name__ == "__main__":
	runMain(Robot_config.prepare_robot_object())
