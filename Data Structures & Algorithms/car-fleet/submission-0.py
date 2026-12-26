class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append((position[i], speed[i]))

        cars.sort(reverse = True)

        fleet = 0
        current_time = 0

        for pos, speed in cars:
            time = (target - pos) / speed

            if time > current_time:
                fleet += 1
                current_time = time

        return fleet

        