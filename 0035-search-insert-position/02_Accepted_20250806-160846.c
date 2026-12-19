int searchInsert(int* a, int numsSize, int target) {
    int l=0,r=numsSize-1,b=0;
    while(l<=r)
    {
        int mid = (l+r)/2;
        if(a[mid]==target){
            b=1;
            return mid;
        }
        else if(a[mid]>target)
        {
            r=mid-1;
        }
        else{
            l=mid+1;
        }
    }
    if(b==0){
        if(target<a[0]){
            return 0;
        }
        for(int i=0;i<numsSize-1;i++){

            if(target>a[i] && target<a[i+1]){
                return i+1;
            }
        }
    }
    return numsSize;
}