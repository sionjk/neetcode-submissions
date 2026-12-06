class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        #Right pass and left pass method 
        #Create output array and variables to store movement and balls 
        answer = [0] * len(boxes)
        moves, balls = 0, 0 
        for i in range(len(boxes)):
            answer[i] = moves + balls
            moves = moves + balls
            balls += int(boxes[i])
        moves, balls = 0, 0
        for i in reversed(range(len(boxes))):
            answer[i] += moves + balls
            moves = moves + balls
            balls += int(boxes[i])
        return answer
        