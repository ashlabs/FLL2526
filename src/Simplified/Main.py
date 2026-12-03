import Robot_config
from Robot import Robot
from BasicSelector import BasicSelector
import Run1 # Flip the rock - Mission 03
import Run2 # Reaching roots - Mission 05
import Run3 # Tangled and Research Platform - Mission 08 and Mission 09

def main(robot : Robot):
	RunSelector = BasicSelector(["~", 1, 2, 3], autoAdvance=True)
	while True:
		RunSelector.selectNext()
		if RunSelector.selectedOption == "~":
			return
		elif RunSelector.selectedOption ==  1:
			Run1.runMain(robot)
		elif RunSelector.selectedOption == 2:
			Run2.runMain(robot)
		elif RunSelector.selectedOption == 3:
			Run3.runMain(robot)

if __name__ == "__main__":
	robot = Robot_config.config_2()
	main(robot)