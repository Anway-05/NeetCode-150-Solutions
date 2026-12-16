from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        freq=Counter(hand)
        for card in hand:
            if freq[card]:
                for i in range(groupSize):
                    if not freq[card+i]:
                        return False
                    freq[card+i]-=1
        return True