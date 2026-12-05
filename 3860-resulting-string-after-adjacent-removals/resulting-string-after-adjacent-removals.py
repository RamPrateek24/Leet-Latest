class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for ch in s:
            if st:
                n = abs(ord(st[-1])-ord(ch))
                if n == 1 or n == 25:
                    st.pop()
                else:
                    st.append(ch)    
            else:
                st.append(ch)
        return ''.join(st)