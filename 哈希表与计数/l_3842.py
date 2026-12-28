from collections import defaultdict

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        status = defaultdict()

        for bulb in bulbs:
            status[bulb] = False

        for bulb in bulbs:

            status[bulb] = not status[bulb]

        res = []
        for k, v in status.items():
            if v:
                res.append(k)
        return res
