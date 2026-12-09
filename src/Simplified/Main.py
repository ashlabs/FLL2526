import Robot_config
from Robot import Robot
from BasicSelector import BasicSelector
import Run1 # Flip the rock - Mission 03
import Run2 # Reaching roots - Mission 05
import Run3 # Tangled and Research Platform - Mission 08 and Mission 09
import Run4 # Drone Survey - Mission 01
import Run5 # Exploding seeds - Mission 02
import Run6 # Biocentric Architecture - Mission 15 and home base 2
import Run7 # Humongous Fungus and Leafcutter Frenzy and window to the past - Mission 07, 06, and 11
import Run8 # Forest Elder - Mission 12
import Run9 # Backup for platform. If vine + platform. does not work, use this run to do only platform
import RunCross # Cross - Mission 10
# For all missions, consider these settings
# robot.Base.settings(
#     straight_speed=500,
#     straight_acceleration=(200, 350), (acceleration and decelleration)
#     turn_rate=100,
#     turn_acceleration=(150, 250) (acceleration and decelleration)
# )

def stop_arm_for_swapping():
	robot.reset()
	robot.MainArm.stop()
	robot.SecondArm.stop()

def main(robot : Robot):
	
	RunSelector = BasicSelector(["~", 7, 8, 10, 4, 5, 2, 3, 1, 9, 6], autoAdvance=True)

	while True:
		# Free the arm motors to mounting
		stop_arm_for_swapping()
		RunSelector.selectNext()
		robot.reset()
		if RunSelector.selectedOption == "~":
			return
		elif RunSelector.selectedOption ==  1:
			Run1.runMain(robot)
		elif RunSelector.selectedOption == 2:
			Run2.runMain(robot)
		elif RunSelector.selectedOption == 3:
			Run3.runMain(robot)
		elif RunSelector.selectedOption == 4:
			Run4.runMain(robot)
		elif RunSelector.selectedOption == 5:
			Run5.runMain(robot)
		elif RunSelector.selectedOption == 6:
			Run6.runMain(robot)
		elif RunSelector.selectedOption == 7:
			Run7.runMain(robot)
		elif RunSelector.selectedOption == 8:
			Run8.runMain(robot)
		elif RunSelector.selectedOption == 9:
			Run9.runMain(robot)
		elif RunSelector.selectedOption == 10:
			RunCross.runMain(robot)

if __name__ == "__main__":
	robot = Robot_config.config_2()
	main(robot)