class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        timeline = [0] * 1001
        for num_passengers, start, end in trips:
            timeline[start] += num_passengers
            timeline[end] -= num_passengers
        
        current_capacity = 0
        for passengers in timeline:
            current_capacity += passengers
            if current_capacity > capacity:
                return False
        return True

s = Solution()
trips = [[2,1,5],[3,3,7]]
capacity = 4
result = s.carPooling(trips, capacity)
print(result)