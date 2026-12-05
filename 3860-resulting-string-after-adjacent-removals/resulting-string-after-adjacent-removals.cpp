class Solution {
public:
    string resultingString(string s) {
        string str;

        for(auto ch: s){
            if(!str.empty()){
                int n = abs(ch-str.back());
                
                if(n == 1 || n == 25){
                    str.pop_back();
                }
                else str.push_back(ch);
            }
            else str.push_back(ch);
        }
        return str;
    }
};