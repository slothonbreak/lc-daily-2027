class Solution:
  def minLights(self, lights: list[int]) -> int:
    ## length
    n = len(lights)

    ## diff array
    diff = [0]*n
    for i,v in enumerate(lights):
      if lights[i] > 0:
        start = max(0, i-v)
        end = min(n-1,i+v)
        diff[start] += 1
        if end+1 < n:
          diff[end+1] -= 1

    ## prefix sum
    visible = [False]*n
    prefix = 0
    for i,d in enumerate(diff):
      prefix += d
      visible[i] = prefix>0
    
    ## install bulbs
    p = 0
    result = 0
    while p < n:
      if visible[p]:
        p += 1
        continue

      ## invisible zone
      result += 1
      ## each bulb illuminates three positions
      p += 3

    return result