from typing import List

class Reactor:
    def __init__(self):
        self.reports = list()
    
    def count_safe(self, reports: List[List[int]]) -> int:
        total_safe: int = 0
        
        for levels in reports:
            safe: bool = True
            increase_mode: bool = True if levels[0] < levels[-1] else False
        
            prev_level: int = levels[0]
            for curr_level in levels[1:]:
                if (increase_mode and curr_level < prev_level) or \
                    (not increase_mode and curr_level > prev_level) or \
                    (abs(curr_level - prev_level) not in [1, 2, 3]):
                    print(f"increase_mode {increase_mode}, prev {prev_level}, curr {curr_level}")
                    safe = False
                    break
                
                prev_level = curr_level
            
            if safe: total_safe += 1
        
        return total_safe
        


reactor = Reactor()
reports = [
    [7,6,4,2,1],
    [1,2,7,8,9],
    [9,7,6,2,1],
    [1,3,2,4,5],
    [8,6,4,4,1],
    [1,3,6,7,9]
]

reports = [
    
    [1,2,3,4,5], # safe
    [7,6,6,6,7], # unsafe
    [5,6,5,6,5], # unsafe
    [0,0,0,0,0], # unsafe
    [1,4,6,9,2], # unsafe
]
print(reactor.count_safe(reports))