class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        flag_0,flag_1,flag_2=False,False,False
        for triplet in triplets:
            if triplet[0]>target[0] or triplet[1]>target[1] or triplet[2]>target[2]:
                continue
            if triplet[0]==target[0]:
                flag_0=True
            if triplet[1]==target[1]:
                flag_1=True
            if triplet[2]==target[2]:
                flag_2=True
        return flag_0 and flag_1 and flag_2
            