import Robot_config
from Robot import Robot
from BasicSelector import BasicSelector
import Run1

def main(robot : Robot):
	RunSelector = BasicSelector(["~", 1], autoAdvance=True)
	while True:
		RunSelector.selectNext()
		if RunSelector.selectedOption == "~":
			return
		elif RunSelector.selectedOption ==  1:
			Run1.runMain(robot)

if __name__ == "__main__":
	robot = Robot_config.config_2()
	main(robot)