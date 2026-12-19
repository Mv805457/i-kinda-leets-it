class Solution {
    public boolean isPalindrome(int x) {
        String a = Integer.toString(x);
        String reversed = new StringBuilder(a).reverse().toString();
        return a.equals(reversed);
    }
}