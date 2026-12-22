class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        reach = []
        position, speed = zip(*sorted(zip(position, speed)))

        fleet = len(position)
        max_speed = (target - position[-1]) / speed[-1]

        for index in range(len(position) -1, 0, -1):
            curr = (target - position[index - 1]) / speed[index - 1]
            if curr <= max_speed:
                fleet -= 1
            else:
                max_speed = curr
        return fleet




