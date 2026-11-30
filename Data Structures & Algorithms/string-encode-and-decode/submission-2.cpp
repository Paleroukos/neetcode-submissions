class Solution {
public:

    string encode(vector<string>& strs) {
        string res = "";
        for (string& s : strs){
            int count = s.size();
            res += to_string(count) + "#" + s;
        }
        return res;

    }

    vector<string> decode(string s) {
        vector<string> res;
        for (int i=0; i < s.size();){
            int j = s.find('#', i);
            int count = stoi(s.substr(i, j - i));
            string word=s.substr(j + 1, count);
            res.push_back(word);
            i=j+1+count;
        }
        return res;

    }
};
