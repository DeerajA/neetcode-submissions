class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        reach = []
        position, speed = zip(*sorted(zip(position, speed)))
        
        for car_i in range(len(position)):
            reach.append((target - position[car_i]) / speed[car_i])

        fleet = len(position)
        max_speed = reach[len(position) -1]

        for index in range(len(position) -1, 0, -1):
            if reach[index - 1] <= max_speed:
                fleet -= 1
            else:
                max_speed = reach[index - 1]
        return fleet




