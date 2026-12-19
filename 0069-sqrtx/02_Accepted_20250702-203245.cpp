class Solution {
public:
    int mySqrt(int x) {
        int l=0,h=x;
        while(l<=h){
            int mid=l+(h-l)/2;
            long long s=(long long)mid*mid;
            if(s<x)
                l=mid+1;
            else if(s==x)
                return mid;
            else
                h=mid-1;
        }
        return (h);
            
    }
};