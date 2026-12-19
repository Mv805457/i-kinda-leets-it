class Solution {
public:
    bool isPalindrome(int x) {
        if (x < 0) return false; 
        if (x >= 0 && x < 10) return true;
        std::string a = std::to_string(x);
        std::string b = a;
        std::reverse(a.begin(), a.end());

        return b == a;
    }
};
