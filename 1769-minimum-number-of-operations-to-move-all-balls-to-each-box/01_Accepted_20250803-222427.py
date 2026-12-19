class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        n = len(boxes)
        answer = [0] * n
        
        # Left to right pass
        count = 0  # how many balls so far
        moves = 0  # total moves needed
        for i in range(n):
            answer[i] += moves
            count += int(boxes[i])
            moves += count
        
        # Right to left pass
        count = 0
        moves = 0
        for i in range(n-1, -1, -1):
            answer[i] += moves
            count += int(boxes[i])
            moves += count
            
        return answer