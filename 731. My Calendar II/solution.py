from sortedcontainers import SortedDict

def decorator2(func):
    def printlogs(self, *args, **kwargs):
        print("input", *args)
        print("start", self.intervals)
        ans = func(self, *args, **kwargs)
        print("end", ans, self.intervals, "\n")
        return ans
    return printlogs

class MyCalendarTwo:

    def __init__(self):
        self.intervals = SortedDict()

    # @decorator2
    def book(self, startTime: int, endTime: int) -> bool:
        self.intervals.setdefault(startTime, 0)
        self.intervals.setdefault(endTime, 0)

        self.intervals[startTime] += 1
        self.intervals[endTime] -= 1

        no_rooms = 0
        for time, bookings in self.intervals.items():
            no_rooms += bookings
            if no_rooms == 3:
                self.intervals[startTime] -= 1
                self.intervals[endTime] += 1
                return False
        
        return True


# Your MyCalendarTwo object will be instantiated and called as such:
# obj = MyCalendarTwo()
# param_1 = obj.book(startTime,endTime)