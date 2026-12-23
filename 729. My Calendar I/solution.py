class MyCalendar:

    def __init__(self):
        self.start_times = []
        self.end_times = {}

    def book(self, startTime: int, endTime: int) -> bool:
        i = bisect.bisect_left(self.start_times, startTime)
        if i == 0:
            if self.start_times and endTime > self.start_times[0]:
                return False
            
            self.start_times = [startTime] + self.start_times
            self.end_times[startTime] = endTime
            return True

        if i == len(self.start_times):
            if self.end_times and startTime < self.end_times[self.start_times[-1]]:
                return False
            
            self.start_times.append(startTime)
            self.end_times[startTime] = endTime
            return True
        
        
        if self.end_times[self.start_times[i-1]] <= startTime and endTime <= self.start_times[i]:
            bisect.insort_left(self.start_times, startTime)
            self.end_times[startTime] = endTime
            return True
        
        return False
        


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)