class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stk = []
        arr = []
        for i in range(len(position)):
            p = position[i]
            s = speed[i]
            tim = self.getTime(target, p,s)
            arr.append((p,s,tim))
        arr.sort(key=lambda t: t[0], reverse=True) #sort from lowest to highest position
        #print("arr = " + str(arr))
        for i in range(len(arr)):
            pos,spd,time = arr[i]
            #while stk and self.getTime(target,stk[-1][0], stk[-1][1]) >= time:
            xt = time
            if stk and stk[-1][2] >= time:
                _,_,t=stk.pop()
                xt = t
            stk.append((pos,spd,xt))
            #print("stk1=" + str(stk))
        #print("stk=" + str(stk))
        return len(stk)
    
    def getTime(self, tar, pos,spd): 
            time = float('inf')
            if spd != 0:
                time = (tar - pos)/spd
                #print("time=" + str(time))
            return time


        