class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        toggle = {}
        for i in bulbs:
            if i in toggle and not toggle[i]:
                toggle[i] = True
            elif i in toggle and toggle[i]:
                toggle[i] = False
            else:
                toggle[i] = True

        res = []
        for i in sorted(toggle.keys()):
            if toggle[i]:
                res.append(i)
        return res