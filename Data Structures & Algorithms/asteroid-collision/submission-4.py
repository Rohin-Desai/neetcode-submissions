class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        """
        -- if stk empty, append incoming.
        --if incoming same sign as top of stack append
        -- if top of stack - and incoming is + they they are moving in opposite directions, append incoming on top of stack.
        --if top of stack + and incoming - then they collide. Resolve based on which magnitude is largest. if incoming wins pop curent and check against top of stack again and consder the iffs again.
        """
        stk = []
        for i in range(len(asteroids)):
            atr = asteroids[i]
            done = False
            while not done:
                if not stk: 
                    stk.append(atr)
                    done = True
                elif stk[-1] > 0 and atr > 0:
                    stk.append(atr)
                    done = True
                elif stk[-1] < 0 and atr < 0:
                    stk.append(atr)
                    done = True
                elif stk[-1] < 0 and atr > 0: #opposite directions
                    stk.append(atr)
                    done = True
                elif stk[-1] > 0 and atr < 0:
                    s = stk[-1]
                    if abs(atr) > abs(s):
                        stk.pop()
                    elif abs(atr) == abs(s):
                        stk.pop()
                        done = True
                    else:
                        done = True
                else:
                    pass
                        
                
        return stk
       
           
    