from tools.maths.mean import mean
def beats_per_minute(intervals_s):
 return 60 / mean(intervals_s)
