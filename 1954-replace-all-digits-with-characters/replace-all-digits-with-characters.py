class Solution:
    def replaceDigits(self, s: str) -> str:
        st = []
        for it in s:
            if it.isalpha():
                st.append(it)
            elif it.isdigit():
                st.append(chr(ord(st[-1])+int(it)))   
        return ''.join(st)