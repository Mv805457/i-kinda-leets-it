# Madhav's LeetCode Journal — 303 Solutions Explained

> A guide to the code you actually submitted — with verified difficulty labels, complexity notes, and every original version.

**349** submissions · **206** Easy · **94** Medium · **3** Hard · **6** languages

## Contents

- [Problem index](#problem-index)
- [Solutions](#solutions)
- [About this guide](#about-this-guide)

## Problem index

| # | Problem | Difficulty | Languages |
|---:|---|:---:|---|
| 1 | [Two Sum](#problem-1) | Easy | Java · Python |
| 2 | [Add Two Numbers](#problem-2) | Medium | C · Python |
| 4 | [Median of Two Sorted Arrays](#problem-4) | Hard | Python |
| 7 | [Reverse Integer](#problem-7) | Medium | C++ · Python |
| 8 | [String to Integer (atoi)](#problem-8) | Medium | C · Python |
| 9 | [Palindrome Number](#problem-9) | Easy | C++ · Java · Python |
| 11 | [Container With Most Water](#problem-11) | Medium | Python |
| 12 | [Integer to Roman](#problem-12) | Medium | Python |
| 13 | [Roman to Integer](#problem-13) | Easy | Python |
| 17 | [Letter Combinations of a Phone Number](#problem-17) | Medium | Python |
| 19 | [Remove Nth Node From End of List](#problem-19) | Medium | Python |
| 20 | [Valid Parentheses](#problem-20) | Easy | Python |
| 21 | [Merge Two Sorted Lists](#problem-21) | Easy | C |
| 28 | [Find the Index of the First Occurrence in a String](#problem-28) | Easy | Python |
| 29 | [Divide Two Integers](#problem-29) | Medium | Python |
| 33 | [Search in Rotated Sorted Array](#problem-33) | Medium | Python |
| 34 | [Find First and Last Position of Element in Sorted Array](#problem-34) | Medium | Python |
| 35 | [Search Insert Position](#problem-35) | Easy | C · Python |
| 36 | [Valid Sudoku](#problem-36) | Medium | Python |
| 40 | [Combination Sum II](#problem-40) | Medium | Python |
| 41 | [First Missing Positive](#problem-41) | Hard | Python |
| 43 | [Multiply Strings](#problem-43) | Medium | Python |
| 48 | [Rotate Image](#problem-48) | Medium | Python |
| 49 | [Group Anagrams](#problem-49) | Medium | Python |
| 50 | [Pow(x, n)](#problem-50) | Medium | Python |
| 53 | [Maximum Subarray](#problem-53) | Medium | Python |
| 58 | [Length of Last Word](#problem-58) | Easy | Python |
| 61 | [Rotate List](#problem-61) | Medium | Python |
| 66 | [Plus One](#problem-66) | Medium | Python |
| 67 | [Add Binary](#problem-67) | Easy | Python |
| 69 | [Sqrt(x)](#problem-69) | Easy | C · C++ · Python |
| 73 | [Set Matrix Zeroes](#problem-73) | Medium | Python |
| 75 | [Sort Colors](#problem-75) | Medium | Python |
| 81 | [Search in Rotated Sorted Array II](#problem-81) | Medium | Python |
| 82 | [Remove Duplicates from Sorted List II](#problem-82) | Medium | Python |
| 83 | [Remove Duplicates from Sorted List](#problem-83) | Easy | C |
| 94 | [Binary Tree Inorder Traversal](#problem-94) | Easy | C++ |
| 95 | [Unique Binary Search Trees II](#problem-95) | Medium | C++ |
| 96 | [Unique Binary Search Trees](#problem-96) | Medium | C · C++ |
| 98 | [Validate Binary Search Tree](#problem-98) | Medium | C |
| 100 | [Same Tree](#problem-100) | Easy | Python |
| 104 | [Maximum Depth of Binary Tree](#problem-104) | Easy | Python |
| 111 | [Minimum Depth of Binary Tree](#problem-111) | Easy | Python |
| 114 | [Flatten Binary Tree to Linked List](#problem-114) | Medium | Python |
| 118 | [Pascal's Triangle](#problem-118) | Easy | Python |
| 121 | [Best Time to Buy and Sell Stock](#problem-121) | Easy | Python |
| 125 | [Valid Palindrome](#problem-125) | Easy | Python |
| 136 | [Single Number](#problem-136) | Easy | Python |
| 141 | [Linked List Cycle](#problem-141) | Easy | Python |
| 148 | [Sort List](#problem-148) | Medium | Python |
| 150 | [Evaluate Reverse Polish Notation](#problem-150) | Medium | Python |
| 151 | [Reverse Words in a String](#problem-151) | Medium | Python |
| 153 | [Find Minimum in Rotated Sorted Array](#problem-153) | Medium | Python |
| 160 | [Intersection of Two Linked Lists](#problem-160) | Easy | Python |
| 162 | [Find Peak Element](#problem-162) | Medium | Python |
| 166 | [Fraction to Recurring Decimal](#problem-166) | Medium | Python |
| 169 | [Majority Element](#problem-169) | Easy | Python |
| 175 | [Combine Two Tables](#problem-175) | Easy | SQL |
| 183 | [Customers Who Never Order](#problem-183) | Easy | Python |
| 190 | [Reverse Bits](#problem-190) | Easy | Python |
| 191 | [Number of 1 Bits](#problem-191) | Easy | Python |
| 195 | [Tenth Line](#problem-195) | Easy | Shell |
| 202 | [Happy Number](#problem-202) | Easy | Python |
| 203 | [Remove Linked List Elements](#problem-203) | Easy | Python |
| 204 | [Count Primes](#problem-204) | Medium | Python |
| 205 | [Isomorphic Strings](#problem-205) | Easy | Python |
| 206 | [Reverse Linked List](#problem-206) | Easy | Python |
| 215 | [Kth Largest Element in an Array](#problem-215) | Medium | Python |
| 217 | [Contains Duplicate](#problem-217) | Easy | Python |
| 226 | [Invert Binary Tree](#problem-226) | Easy | Python |
| 227 | [Basic Calculator II](#problem-227) | Medium | Python |
| 228 | [Summary Ranges](#problem-228) | Easy | Python |
| 231 | [Power of Two](#problem-231) | Easy | Python |
| 234 | [Palindrome Linked List](#problem-234) | Easy | Python |
| 237 | [Delete Node in a Linked List](#problem-237) | Medium | Python |
| 242 | [Valid Anagram](#problem-242) | Easy | Python |
| 258 | [Add Digits](#problem-258) | Easy | Python |
| 260 | [Single Number III](#problem-260) | Medium | Python |
| 268 | [Missing Number](#problem-268) | Easy | Python |
| 278 | [First Bad Version](#problem-278) | Easy | Python |
| 283 | [Move Zeroes](#problem-283) | Easy | Python |
| 290 | [Word Pattern](#problem-290) | Easy | Python |
| 326 | [Power of Three](#problem-326) | Easy | C · Python |
| 342 | [Power of Four](#problem-342) | Easy | Python |
| 344 | [Reverse String](#problem-344) | Easy | Python |
| 345 | [Reverse Vowels of a String](#problem-345) | Easy | Python |
| 347 | [Top K Frequent Elements](#problem-347) | Medium | Python |
| 349 | [Intersection of Two Arrays](#problem-349) | Easy | Python |
| 367 | [Valid Perfect Square](#problem-367) | Easy | Python |
| 371 | [Sum of Two Integers](#problem-371) | Medium | Python |
| 372 | [Super Pow](#problem-372) | Medium | Python |
| 374 | [Guess Number Higher or Lower](#problem-374) | Easy | Python |
| 382 | [Linked List Random Node](#problem-382) | Medium | Python |
| 383 | [Ransom Note](#problem-383) | Easy | Python |
| 387 | [First Unique Character in a String](#problem-387) | Easy | Python |
| 389 | [Find the Difference](#problem-389) | Easy | Python |
| 392 | [Is Subsequence](#problem-392) | Easy | Python |
| 396 | [Rotate Function](#problem-396) | Medium | Python |
| 412 | [Fizz Buzz](#problem-412) | Easy | Python |
| 414 | [Third Maximum Number](#problem-414) | Easy | Python |
| 415 | [Add Strings](#problem-415) | Easy | Python |
| 442 | [Find All Duplicates in an Array](#problem-442) | Medium | Python |
| 445 | [Add Two Numbers II](#problem-445) | Medium | Python |
| 448 | [Find All Numbers Disappeared in an Array](#problem-448) | Easy | Python |
| 451 | [Sort Characters By Frequency](#problem-451) | Medium | Python |
| 470 | [Implement Rand10() Using Rand7()](#problem-470) | Medium | Python |
| 478 | [Generate Random Point in a Circle](#problem-478) | Medium | Python |
| 492 | [Construct the Rectangle](#problem-492) | Easy | Python |
| 500 | [Keyboard Row](#problem-500) | Easy | Python |
| 504 | [Base 7](#problem-504) | Easy | Python |
| 509 | [Fibonacci Number](#problem-509) | Easy | Python |
| 540 | [Single Element in a Sorted Array](#problem-540) | Medium | Python |
| 557 | [Reverse Words in a String III](#problem-557) | Easy | Python |
| 575 | [Distribute Candies](#problem-575) | Easy | Python |
| 593 | [Valid Square](#problem-593) | Medium | Python |
| 628 | [Maximum Product of Three Numbers](#problem-628) | Easy | Python |
| 641 | [Design Circular Deque](#problem-641) | Medium | Python |
| 680 | [Valid Palindrome II](#problem-680) | Easy | Python |
| 692 | [Top K Frequent Words](#problem-692) | Medium | Python |
| 704 | [Binary Search](#problem-704) | Easy | C |
| 728 | [Self Dividing Numbers](#problem-728) | Easy | Python |
| 744 | [Find Smallest Letter Greater Than Target](#problem-744) | Easy | C |
| 747 | [Largest Number At Least Twice of Others](#problem-747) | Easy | Python |
| 786 | [K-th Smallest Prime Fraction](#problem-786) | Medium | Python |
| 804 | [Unique Morse Code Words](#problem-804) | Easy | Python |
| 824 | [Goat Latin](#problem-824) | Easy | Python |
| 832 | [Flipping an Image](#problem-832) | Easy | Python |
| 844 | [Backspace String Compare](#problem-844) | Easy | Python |
| 852 | [Peak Index in a Mountain Array](#problem-852) | Medium | Python |
| 875 | [Koko Eating Bananas](#problem-875) | Medium | Python |
| 876 | [Middle of the Linked List](#problem-876) | Easy | Python |
| 884 | [Uncommon Words from Two Sentences](#problem-884) | Easy | Python |
| 905 | [Sort Array By Parity](#problem-905) | Easy | Python |
| 912 | [Sort an Array](#problem-912) | Medium | Python |
| 917 | [Reverse Only Letters](#problem-917) | Easy | Python |
| 922 | [Sort Array By Parity II](#problem-922) | Easy | Python |
| 961 | [N-Repeated Element in Size 2N Array](#problem-961) | Easy | Python |
| 977 | [Squares of a Sorted Array](#problem-977) | Easy | Python |
| 989 | [Add to Array-Form of Integer](#problem-989) | Medium | Python |
| 1010 | [Pairs of Songs With Total Durations Divisible by 60](#problem-1010) | Medium | Python |
| 1037 | [Valid Boomerang](#problem-1037) | Easy | Python |
| 1038 | [Binary Search Tree to Greater Sum Tree](#problem-1038) | Medium | Python |
| 1108 | [Defanging an IP Address](#problem-1108) | Easy | Python |
| 1128 | [Number of Equivalent Domino Pairs](#problem-1128) | Easy | Python |
| 1189 | [Maximum Number of Balloons](#problem-1189) | Easy | Python |
| 1281 | [Subtract the Product and Sum of Digits of an Integer](#problem-1281) | Easy | Python |
| 1282 | [Group the People Given the Group Size They Belong To](#problem-1282) | Medium | Python |
| 1290 | [Convert Binary Number in a Linked List to Integer](#problem-1290) | Easy | Python |
| 1295 | [Find Numbers with Even Number of Digits](#problem-1295) | Easy | Python |
| 1302 | [Deepest Leaves Sum](#problem-1302) | Medium | Python |
| 1304 | [Find N Unique Integers Sum up to Zero](#problem-1304) | Easy | Python |
| 1323 | [Maximum 69 Number](#problem-1323) | Easy | Python |
| 1331 | [Rank Transform of an Array](#problem-1331) | Easy | Python |
| 1342 | [Number of Steps to Reduce a Number to Zero](#problem-1342) | Easy | Python |
| 1346 | [Check If N and Its Double Exist](#problem-1346) | Easy | Python |
| 1351 | [Count Negative Numbers in a Sorted Matrix](#problem-1351) | Easy | Python |
| 1365 | [How Many Numbers Are Smaller Than the Current Number](#problem-1365) | Easy | Python |
| 1390 | [Four Divisors](#problem-1390) | Medium | Python |
| 1408 | [String Matching in an Array](#problem-1408) | Easy | Python |
| 1464 | [Maximum Product of Two Elements in an Array](#problem-1464) | Easy | Python |
| 1492 | [The kth Factor of n](#problem-1492) | Medium | Python |
| 1497 | [Check If Array Pairs Are Divisible by k](#problem-1497) | Medium | Python |
| 1502 | [Can Make Arithmetic Progression From Sequence](#problem-1502) | Easy | Python |
| 1523 | [Count Odd Numbers in an Interval Range](#problem-1523) | Easy | Python |
| 1539 | [Kth Missing Positive Number](#problem-1539) | Easy | Python |
| 1556 | [Thousand Separator](#problem-1556) | Easy | Python |
| 1588 | [Sum of All Odd Length Subarrays](#problem-1588) | Easy | Python |
| 1598 | [Crawler Log Folder](#problem-1598) | Easy | Python |
| 1624 | [Largest Substring Between Two Equal Characters](#problem-1624) | Easy | Python |
| 1629 | [Slowest Key](#problem-1629) | Easy | Python |
| 1662 | [Check If Two String Arrays are Equivalent](#problem-1662) | Easy | Python |
| 1669 | [Merge In Between Linked Lists](#problem-1669) | Medium | Python |
| 1684 | [Count the Number of Consistent Strings](#problem-1684) | Easy | Python |
| 1688 | [Count of Matches in Tournament](#problem-1688) | Easy | Python |
| 1689 | [Partitioning Into Minimum Number Of Deci-Binary Numbers](#problem-1689) | Medium | Python |
| 1721 | [Swapping Nodes in a Linked List](#problem-1721) | Medium | Python |
| 1748 | [Sum of Unique Elements](#problem-1748) | Easy | Python |
| 1769 | [Minimum Number of Operations to Move All Balls to Each Box](#problem-1769) | Medium | Python |
| 1780 | [Check if Number is a Sum of Powers of Three](#problem-1780) | Medium | Python |
| 1790 | [Check if One String Swap Can Make Strings Equal](#problem-1790) | Easy | Python |
| 1796 | [Second Largest Digit in a String](#problem-1796) | Easy | Python |
| 1812 | [Determine Color of a Chessboard Square](#problem-1812) | Easy | Python |
| 1816 | [Truncate Sentence](#problem-1816) | Easy | Python |
| 1823 | [Find the Winner of the Circular Game](#problem-1823) | Medium | Python |
| 1828 | [Queries on Number of Points Inside a Circle](#problem-1828) | Medium | Python |
| 1832 | [Check if the Sentence Is Pangram](#problem-1832) | Easy | Python |
| 1833 | [Maximum Ice Cream Bars](#problem-1833) | Medium | Python |
| 1859 | [Sorting the Sentence](#problem-1859) | Easy | Python |
| 1909 | [Remove One Element to Make the Array Strictly Increasing](#problem-1909) | Easy | Python |
| 1920 | [Build Array from Permutation](#problem-1920) | Easy | Python |
| 1929 | [Concatenation of Array](#problem-1929) | Easy | Python |
| 1979 | [Find Greatest Common Divisor of Array](#problem-1979) | Easy | Python |
| 1980 | [Find Unique Binary String](#problem-1980) | Medium | Python |
| 2000 | [Reverse Prefix of Word](#problem-2000) | Easy | Python |
| 2011 | [Final Value of Variable After Performing Operations](#problem-2011) | Easy | Python |
| 2044 | [Count Number of Maximum Bitwise-OR Subsets](#problem-2044) | Medium | Python |
| 2085 | [Count Common Words With One Occurrence](#problem-2085) | Easy | Python |
| 2089 | [Find Target Indices After Sorting Array](#problem-2089) | Easy | Python |
| 2095 | [Delete the Middle Node of a Linked List](#problem-2095) | Medium | Python |
| 2108 | [Find First Palindromic String in the Array](#problem-2108) | Easy | Python |
| 2114 | [Maximum Number of Words Found in Sentences](#problem-2114) | Easy | Python |
| 2119 | [A Number After a Double Reversal](#problem-2119) | Easy | Python |
| 2154 | [Keep Multiplying Found Values by Two](#problem-2154) | Easy | Python |
| 2160 | [Minimum Sum of Four Digit Number After Splitting Digits](#problem-2160) | Easy | Python |
| 2161 | [Partition Array According to Given Pivot](#problem-2161) | Medium | Python |
| 2181 | [Merge Nodes in Between Zeros](#problem-2181) | Medium | Python |
| 2185 | [Counting Words With a Given Prefix](#problem-2185) | Easy | Python |
| 2221 | [Find Triangular Sum of an Array](#problem-2221) | Medium | Python |
| 2235 | [Add Two Integers](#problem-2235) | Easy | Python |
| 2264 | [Largest 3-Same-Digit Number in String](#problem-2264) | Easy | Python |
| 2325 | [Decode the Message](#problem-2325) | Easy | Python |
| 2341 | [Maximum Number of Pairs in Array](#problem-2341) | Easy | Python |
| 2396 | [Strictly Palindromic Number](#problem-2396) | Medium | Python |
| 2404 | [Most Frequent Even Element](#problem-2404) | Easy | Python |
| 2413 | [Smallest Even Multiple](#problem-2413) | Easy | Python |
| 2415 | [Reverse Odd Levels of Binary Tree](#problem-2415) | Medium | Python |
| 2416 | [Sum of Prefix Scores of Strings](#problem-2416) | Hard | Python |
| 2418 | [Sort the People](#problem-2418) | Easy | Python |
| 2423 | [Remove Letter To Equalize Frequency](#problem-2423) | Easy | Python |
| 2427 | [Number of Common Factors](#problem-2427) | Easy | Python |
| 2433 | [Find The Original Array of Prefix Xor](#problem-2433) | Medium | Python |
| 2441 | [Largest Positive Integer That Exists With Its Negative](#problem-2441) | Easy | Python |
| 2469 | [Convert the Temperature](#problem-2469) | Easy | Python |
| 2485 | [Find the Pivot Integer](#problem-2485) | Easy | Python |
| 2496 | [Maximum Value of a String in an Array](#problem-2496) | Easy | Python |
| 2501 | [Longest Square Streak in an Array](#problem-2501) | Medium | Python |
| 2520 | [Count the Digits That Divide a Number](#problem-2520) | Easy | Python |
| 2529 | [Maximum Count of Positive Integer and Negative Integer](#problem-2529) | Easy | Python |
| 2535 | [Difference Between Element Sum and Digit Sum of an Array](#problem-2535) | Easy | Python |
| 2540 | [Minimum Common Value](#problem-2540) | Easy | Python |
| 2544 | [Alternating Digit Sum](#problem-2544) | Easy | Python |
| 2558 | [Take Gifts From the Richest Pile](#problem-2558) | Easy | Python |
| 2566 | [Maximum Difference by Remapping a Digit](#problem-2566) | Easy | Python |
| 2651 | [Calculate Delayed Arrival Time](#problem-2651) | Easy | Python |
| 2652 | [Sum Multiples](#problem-2652) | Easy | Python |
| 2729 | [Check if The Number is Fascinating](#problem-2729) | Easy | Python |
| 2733 | [Neither Minimum nor Maximum](#problem-2733) | Easy | Python |
| 2784 | [Check if Array is Good](#problem-2784) | Easy | Python |
| 2807 | [Insert Greatest Common Divisors in Linked List](#problem-2807) | Medium | Python |
| 2816 | [Double a Number Represented as a Linked List](#problem-2816) | Medium | Python |
| 2833 | [Furthest Point From Origin](#problem-2833) | Easy | Python |
| 2864 | [Maximum Odd Binary Number](#problem-2864) | Easy | Python |
| 2894 | [Divisible and Non-divisible Sums Difference](#problem-2894) | Easy | Python |
| 2942 | [Find Words Containing Character](#problem-2942) | Easy | Python |
| 2965 | [Find Missing and Repeated Values](#problem-2965) | Easy | Python |
| 3005 | [Count Elements With Maximum Frequency](#problem-3005) | Easy | Python |
| 3046 | [Split the Array](#problem-3046) | Easy | Python |
| 3079 | [Find the Sum of Encrypted Integers](#problem-3079) | Easy | Python |
| 3099 | [Harshad Number](#problem-3099) | Easy | Python |
| 3110 | [Score of a String](#problem-3110) | Easy | Python |
| 3120 | [Count the Number of Special Characters I](#problem-3120) | Easy | Python |
| 3131 | [Find the Integer Added to Array I](#problem-3131) | Easy | Python |
| 3158 | [Find the XOR of Numbers Which Appear Twice](#problem-3158) | Easy | Python |
| 3190 | [Find Minimum Operations to Make All Elements Divisible by Three](#problem-3190) | Easy | Python |
| 3211 | [Generate Binary Strings Without Adjacent Zeros](#problem-3211) | Medium | Python |
| 3217 | [Delete Nodes From Linked List Present in Array](#problem-3217) | Medium | Python |
| 3232 | [Find if Digit Game Can Be Won](#problem-3232) | Easy | Python |
| 3248 | [Snake in Matrix](#problem-3248) | Easy | Python |
| 3264 | [Final Array State After K Multiplication Operations I](#problem-3264) | Easy | Python |
| 3280 | [Convert Date to Binary](#problem-3280) | Easy | Python |
| 3300 | [Minimum Element After Replacement With Digit Sum](#problem-3300) | Easy | Python |
| 3345 | [Smallest Divisible Digit Product I](#problem-3345) | Easy | Python |
| 3432 | [Count Partitions with Even Sum Difference](#problem-3432) | Easy | Python |
| 3438 | [Find Valid Pair of Adjacent Digits in String](#problem-3438) | Easy | Python |
| 3467 | [Transform Array by Parity](#problem-3467) | Easy | Python |
| 3498 | [Reverse Degree of a String](#problem-3498) | Easy | Python |
| 3512 | [Minimum Operations to Make Array Sum Divisible by K](#problem-3512) | Easy | Python |
| 3516 | [Find Closest Person](#problem-3516) | Easy | Python |
| 3536 | [Maximum Product of Two Digits](#problem-3536) | Easy | Python |
| 3541 | [Find Most Frequent Vowel and Consonant](#problem-3541) | Easy | Python |
| 3550 | [Smallest Index With Digit Sum Equal to Index](#problem-3550) | Easy | Python |
| 3582 | [Generate Tag for Video Caption](#problem-3582) | Easy | Python |
| 3622 | [Check Divisibility by Digit Sum and Product](#problem-3622) | Easy | Python |
| 3658 | [GCD of Odd and Even Sums](#problem-3658) | Easy | Python |
| 3663 | [Find The Least Frequent Digit](#problem-3663) | Easy | Python |
| 3668 | [Restore Finishing Order](#problem-3668) | Easy | Python |
| 3675 | [Minimum Operations to Transform String](#problem-3675) | Medium | Python |
| 3697 | [Compute Decimal Representation](#problem-3697) | Easy | Python |
| 3701 | [Compute Alternating Sum](#problem-3701) | Easy | Python |
| 3707 | [Equal Score Substrings](#problem-3707) | Easy | Python |
| 3708 | [Longest Fibonacci Subarray](#problem-3708) | Medium | Python |
| 3712 | [Sum of Elements With Frequency Divisible by K](#problem-3712) | Easy | Python |
| 3718 | [Smallest Missing Multiple of K](#problem-3718) | Easy | Python |
| 3726 | [Remove Zeros in Decimal Representation](#problem-3726) | Easy | Python |
| 3727 | [Maximum Alternating Sum of Squares](#problem-3727) | Medium | Python |
| 3731 | [Find Missing Elements](#problem-3731) | Easy | Python |
| 3732 | [Maximum Product of Three Elements After One Replacement](#problem-3732) | Medium | Python |
| 3736 | [Minimum Moves to Equal Array Elements III](#problem-3736) | Easy | Python |
| 3745 | [Maximize Expression of Three Elements](#problem-3745) | Easy | Python |
| 3750 | [Minimum Number of Flips to Reverse Binary String](#problem-3750) | Easy | Python |
| 3754 | [Concatenate Non-Zero Digits and Multiply by Sum I](#problem-3754) | Easy | Python |
| 3760 | [Maximum Substrings With Distinct Start](#problem-3760) | Medium | Python |
| 3780 | [Maximum Sum of Three Numbers Divisible by Three](#problem-3780) | Medium | Python |
| 3783 | [Mirror Distance of an Integer](#problem-3783) | Easy | Python |
| 3794 | [Reverse String Prefix](#problem-3794) | Easy | Python |
| 3894 | [Traffic Signal Color](#problem-3894) | Easy | Python |
| 3895 | [Count Digit Appearances](#problem-3895) | Medium | Python |
| 3925 | [Concatenate Array With Reverse](#problem-3925) | Easy | Python |
| 3940 | [Limit Occurrences in Sorted Array](#problem-3940) | Easy | Python |
| 3941 | [Password Strength](#problem-3941) | Medium | Python |
| 3945 | [Digit Frequency Score](#problem-3945) | Easy | Python |
| 3986 | [Number of Elapsed Seconds Between Two Times](#problem-3986) | Easy | Python |
| 4020 | [Elevator Requests I](#problem-4020) | Easy | Python |

## Solutions

<a id="problem-1"></a>

### 1. Two Sum

**Easy** · Java · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/two-sum/)

**My approach:** Exhaustive pair search

**How I solved it:** I fix an index i and try every later index j. When nums\[i\] + nums\[j\] equals target, I return the two indices. Starting j at i + 1 prevents reusing the same element and visits each unordered pair once. The Python and Java submissions use the same approach.

**Time & space:** O(n²) time; O(1) auxiliary space, where n is the array length.

**Implementation note:** A hash map could reduce expected time to O(n), but that is not the algorithm in these submissions.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-04 19:07:21</summary>

`01_Accepted_20250304-190721.py`

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        for i in range(0,len(nums)-1):
            for j in range(i+1,len(nums)):
                if (nums[i] + nums[j] == target):
                    return[i, j]
        
```

</details>

<details>
<summary>Version 02 · Java · 2025-03-26 17:30:18</summary>

`02_Accepted_20250326-173018.java`

```java
class Solution 
{
    public int[] twoSum(int[] nums, int target) 
    {
        int n = nums.length;
        for (int i = 0; i < n - 1; i++) 
            for (int j = i + 1; j < n; j++) 
                if (nums[i] + nums[j] == target) 
                    return new int[]{i, j};
        return new int[]{};
    }
}
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2"></a>

### 2. Add Two Numbers

**Medium** · C · Python · 3 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/add-two-numbers/)

**My approach:** Linked-list addition, with two versions

**How I solved it:** The first Python submission converts each reversed digit list into a whole integer, adds them, and extracts result digits using remainder and division by 10. The later Python and C submissions add corresponding nodes directly: sum the two digits and carry, append sum modulo 10, then carry sum divided by 10 forward. The loop continues for a leftover carry, so 9 + 1 produces nodes 0 → 1.

**Time & space:** Later versions: O(m+n) time, O(1) auxiliary space plus O(max(m,n)) result nodes. First version: O(m+n) digit iterations, but arbitrary-size integer operations add cost and storage.

**Implementation note:** The direct carry versions avoid building large whole-number intermediates.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-24 08:49:16</summary>

`01_Accepted_20250824-084916.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # Convert linked list to number
        def list_to_num(node):
            num, place = 0, 1
            while node:
                num += node.val * place
                place *= 10
                node = node.next
            return num

        n1 = list_to_num(l1)
        n2 = list_to_num(l2)

        total = n1 + n2

        # Convert number back to linked list
        dummy = ListNode(0)
        curr = dummy

        if total == 0:  # edge case
            return ListNode(0)

        while total > 0:
            digit = total % 10
            curr.next = ListNode(digit)
            curr = curr.next
            total //= 10

        return dummy.next

```

</details>

<details>
<summary>Version 02 · Python · 2025-08-24 08:52:18</summary>

`02_Accepted_20250824-085218.py`

```python
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            total = x + y + carry
            carry = total // 10
            curr.next = ListNode(total % 10)

            curr = curr.next
            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return dummy.next

```

</details>

<details>
<summary>Version 03 · C · 2025-08-24 08:55:48</summary>

`03_Accepted_20250824-085548.c`

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
 struct ListNode* newNode(int val) {
    struct ListNode* node = (struct ListNode*)malloc(sizeof(struct ListNode));
    node->val = val;
    node->next = NULL;
    return node;
}
struct ListNode* addTwoNumbers(struct ListNode* l1, struct ListNode* l2) {
    struct ListNode dummy;  // dummy head node
    struct ListNode* curr = &dummy;
    dummy.next = NULL;

    int carry = 0;

    while (l1 != NULL || l2 != NULL || carry != 0) {
        int x = (l1 != NULL) ? l1->val : 0;
        int y = (l2 != NULL) ? l2->val : 0;

        int total = x + y + carry;
        carry = total / 10;

        curr->next = newNode(total % 10);
        curr = curr->next;

        if (l1 != NULL) l1 = l1->next;
        if (l2 != NULL) l2 = l2->next;
    }

    return dummy.next;
}

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-4"></a>

### 4. Median of Two Sorted Arrays

**Hard** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/median-of-two-sorted-arrays/)

**My approach:** Combine, sort, and select the middle

**How I solved it:** I combine the two arrays and sort the resulting sequence. For odd length I return the middle value; for even length I average the two middle values. The first submission creates a new combined list. The second extends nums1 and sorts it, changing the input. Sorting puts every value in rank order, making the middle position the median.

**Time & space:** O(N log N) general sorting upper bound and O(N) storage, N=m+n; Python Timsort can exploit the two already-sorted runs and be linear here.

**Implementation note:** This does not meet the problem's requested O(log(m+n)) algorithm, even though the export labels it accepted.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-08 11:30:06</summary>

`01_Accepted_20251008-113006.py`

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        l=sorted(nums1+nums2)
        n=len(l)
        if n % 2 == 0:
            median_value = (float)(l[n//2 - 1] + l[n//2]) / 2
        else:
            median_value = (float)(l[(n-1)//2])
        return median_value
```

</details>

<details>
<summary>Version 02 · Python · 2025-10-08 11:32:38</summary>

`02_Accepted_20251008-113238.py`

```python
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums1.extend(nums2)
        nums1.sort()
        n=len(nums1)
        if n % 2 == 0:
            median_value = (float)(nums1[n//2 - 1] + nums1[n//2]) / 2
        else:
            median_value = (float)(nums1[(n-1)//2])
        return median_value
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-7"></a>

### 7. Reverse Integer

**Medium** · C++ · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-integer/)

**My approach:** Reverse decimal digits

**How I solved it:** The Python version reverses the magnitude's string, restores a minus sign when needed, converts back to an integer, and checks the signed 32-bit range. The C++ version repeatedly removes the last digit with modulo 10 and appends it to ans using ans\*10+digit. Both preserve the sign and discard leading zeroes in the reversed number.

**Time & space:** Python: O(d) digit/string work and O(d) space. C++: O(d) time and O(1) space; d is the number of digits, bounded for 32-bit inputs.

**Implementation note:** The C++ precheck relies on the 32-bit input range; a reusable overflow guard should also check the final digit when ans equals a boundary quotient.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-29 10:19:15</summary>

`01_Accepted_20250329-101915.py`

```python
class Solution:
    def reverse(self, x: int) -> int:
        xs = str(x)
        if x < 0:
            xs = xs[1:] 
            xs = '-' + xs[::-1]  
        else:
            xs = xs[::-1]
        res = int(xs)
        if ((res > (2**31 - 1)) or (res < -2**31)):
            return 0
        return res
```

</details>

<details>
<summary>Version 02 · C++ · 2025-04-21 23:21:58</summary>

`02_Accepted_20250421-232158.cpp`

```cpp
class Solution {
public:
    int reverse(int x) {
        int ans = 0;
        while (x != 0) {
            int digit = x % 10;
            if ((ans > INT_MAX / 10) || (ans < INT_MIN / 10)) {
                return 0;
            }
            
            ans = ans * 10 + digit;
            x = x / 10;
        }
        return ans;
    }
};
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-8"></a>

### 8. String to Integer (atoi)

**Medium** · C · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/string-to-integer-atoi/)

**My approach:** Parse a signed decimal prefix

**How I solved it:** I skip leading whitespace, read an optional sign, then accumulate decimal digits until the first non-digit. Each digit updates value = value\*10 + digit. Finally I clamp to the signed 32-bit range. Python clamps after parsing; C checks the range after each digit and can return early.

**Time & space:** O(n) character scanning. Python uses O(n) space for strip and potentially large integer storage; C uses O(1) space under the judge's integer-width assumptions.

**Implementation note:** The C version assumes long is wider than int, as on typical Linux judges; that is not true on every platform.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-18 23:59:34</summary>

`01_Accepted_20250418-235934.py`

```python
class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.strip()
        if not s:
            return 0
        sign = 1
        index = 0
        if s[0] in "-+":
            sign = -1 if s[0] == "-" else 1
            index += 1
        result = 0
        while index < len(s) and s[index].isdigit():
            result = result * 10 + int(s[index])
            index += 1
        result *= sign
        result = max(-2**31, min(result, 2**31 - 1))
        return result

```

</details>

<details>
<summary>Version 02 · C · 2025-08-24 09:25:56</summary>

`02_Accepted_20250824-092556.c`

```c
int myAtoi(char* s) {
    int k = strlen(s);
    int i = 0;
    int sign = 1;
    long val = 0;  // use long to detect overflow

    // skip leading spaces
    while (i < k && s[i] == ' ') {
        i++;
    }

    // check sign
    if (i < k && (s[i] == '+' || s[i] == '-')) {
        if (s[i] == '-') sign = -1;
        i++;
    }

    // process digits
    while (i < k) {
        int as = s[i];
        if (as >= '0' && as <= '9') {
            val = val * 10 + (as - '0');

            // overflow check
            if (val * sign > INT_MAX) return INT_MAX;
            if (val * sign < INT_MIN) return INT_MIN;
        } else {
            break; // stop at first non-digit
        }
        i++;
    }

    return (int)(val * sign);
}

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-9"></a>

### 9. Palindrome Number

**Easy** · C++ · Java · Python · 3 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/palindrome-number/)

**My approach:** Compare with reversed decimal text

**How I solved it:** I turn the integer into decimal text, create its reversal, and compare the two. Equal strings mean the digits read the same in both directions. Python builds the reversal one character at a time; Java uses StringBuilder.reverse; C++ copies and reverses the string and explicitly rejects negatives.

**Time & space:** For d digits: Java/C++ O(d) time and O(d) space. Python repeated immutable concatenation has an O(d²) conservative bound and O(d) peak space. Digits are bounded by the problem's integer range.

**Implementation note:** The minus sign makes a negative number fail the palindrome comparison.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-04 19:12:12</summary>

`01_Accepted_20250304-191212.py`

```python
class Solution:
    def isPalindrome(self, x: int) -> bool:
        s=str(x);
        j=""
        for i in range(len(s)-1,-1,-1):
            j=j+s[i]
            
        if(s==j):
            return True
        else:
            return False

        
```

</details>

<details>
<summary>Version 02 · Java · 2025-03-26 18:16:50</summary>

`02_Accepted_20250326-181650.java`

```java
class Solution {
    public boolean isPalindrome(int x) {
        String a = Integer.toString(x);
        String reversed = new StringBuilder(a).reverse().toString();
        return a.equals(reversed);
    }
}
```

</details>

<details>
<summary>Version 03 · C++ · 2025-04-21 23:32:26</summary>

`03_Accepted_20250421-233226.cpp`

```cpp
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

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-11"></a>

### 11. Container With Most Water

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/container-with-most-water/)

**My approach:** Two pointers at the container edges

**How I solved it:** I start at the leftmost and rightmost heights. Their area is width times the shorter height, and I keep the largest area seen. I then move the pointer at the shorter wall inward. Keeping that shorter wall while reducing width cannot improve the area, so discarding it cannot lose a better solution involving it.

**Time & space:** O(n) time and O(1) auxiliary space.

**Implementation note:** Each iteration removes one candidate boundary, so the pointers meet after at most n-1 moves.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-29 10:37:46</summary>

`01_Accepted_20250329-103746.py`

```python
class Solution:
    def maxArea(self, h: List[int]) -> int:
        left = 0
        right = len(h) - 1
        max_area = 0
        while left < right:
            width = right - left
            height = min(h[left], h[right])
            max_area = max(max_area, width * height)
            if h[left] < h[right]:
                left += 1
            else:
                right -= 1
        return(max_area)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-12"></a>

### 12. Integer to Roman

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/integer-to-roman/)

**My approach:** Greedy Roman place-value construction

**How I solved it:** I process thousands, hundreds, tens, and units in descending order. I explicitly handle subtractive forms such as CM, CD, XC, XL, IX, and IV, then append repeated symbols for what remains. Taking the largest valid symbol group first gives the conventional Roman representation for the allowed range.

**Time & space:** O(1) time and space for the stated range 1..3999; output length is bounded.

**Implementation note:** The branch order matters: 900 must be handled before 500, and 9 before 5.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-29 10:48:13</summary>

`01_Accepted_20250329-104813.py`

```python
class Solution:
    def intToRoman(self, num: int) -> str:
        ans=""
        if num>=1000:
            ans="M"*(num//1000)
            num=num%1000
        if num>=900:
                ans+="CM"
                num-=900
        elif num>=500:
                ans+="D"
                num-=500
        elif num>=400:
                ans+="CD"
                num-=400
        ans+="C"*(num//100)
        num=num%100
        if num>=90:
                ans+="XC"
                num-=90
        elif num>=50:
                ans+="L"
                num-=50
        elif num>=40:
                ans+="XL"
                num-=40
        ans+="X"*(num//10)
        num=num%10
        if num>=9:
                ans+="IX"
                num-=9
        elif num>=5:
                ans+="V"
                num-=5
        elif num>=4:
                ans+="IV"
                num-=4
        ans+="I"*num
        return(ans)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-13"></a>

### 13. Roman to Integer

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/roman-to-integer/)

**My approach:** Roman scan with subtractive corrections

**How I solved it:** I scan symbols left to right and normally add their value. When a larger symbol follows a valid smaller one, I add a corrected amount because the smaller value was already counted. For example, I first adds 1, then V adds 4-1, giving IV = 4. The same correction handles IX, XL, XC, CD, and CM.

**Time & space:** O(n) time and O(1) auxiliary space, n=len(s).

**Implementation note:** The broad try/except and variable y do not contribute to the intended calculation on valid Roman input.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-04 19:47:14</summary>

`01_Accepted_20250304-194714.py`

```python
class Solution:
    def romanToInt(self, s: str) -> int:
        z = 0
        y = 0
        for i in range(len(s)):
            try:
                if s[i] == "M":
                    if i > 0 and s[i - 1] == "C":
                        z += 900 - 100
                    else:
                        z += 1000
                elif s[i] == "D":
                    if i > 0 and s[i - 1] == "C":
                        z += 400 - 100
                    else:
                        z += 500
                elif s[i] == "C":
                    if i > 0 and s[i - 1] == "X":
                        z += 90 - 10
                    else:
                        z += 100
                elif s[i] == "L":
                    if i > 0 and s[i - 1] == "X":
                        z += 40 - 10
                    else:
                        z += 50
                elif s[i] == "X":
                    if i > 0 and s[i - 1] == "I":
                        z += 9 - 1
                    else:
                        z += 10
                elif s[i] == "V":
                    if i > 0 and s[i - 1] == "I":
                        z += 4 - 1
                    else:
                        z += 5
                elif s[i] == "I":
                    z += 1
            except:
                y = 1
        return z

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-17"></a>

### 17. Letter Combinations of a Phone Number

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)

**My approach:** Recursive Cartesian product

**How I solved it:** I map each phone digit to its letters. Recursion first finds all combinations for the remaining digits; I prepend every possible current letter to every returned suffix. The one-digit case returns that digit's letters, and empty input returns no combinations. This enumerates every independent letter choice exactly once.

**Time & space:** O(k\*4^k) worst-case time and output space, where k is the digit count; recursion and slicing add smaller overhead.

**Implementation note:** Digits with four letters determine the worst-case bound.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-11-03 19:53:48</summary>

`01_Accepted_20251103-195348.py`

```python
class Solution:
    def __init__(self):
        self.b = ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        if len(digits) == 1:
            return list(self.b[int(digits[0]) - 2])
        current = self.b[int(digits[0]) - 2]
        rest = self.letterCombinations(digits[1:])
        return [c + r for c in current for r in rest]

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-19"></a>

### 19. Remove Nth Node From End of List

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)

**My approach:** Copy values, delete, and rebuild

**How I solved it:** I traverse the linked list and collect its values in a Python list. The element at index -n is the nth value from the end, so I delete it and rebuild a new linked list from the remaining values. Their relative order stays unchanged.

**Time & space:** O(L) time and O(L) auxiliary/output storage, where L is the list length.

**Implementation note:** This returns newly allocated nodes rather than removing a node in place.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-25 20:24:32</summary>

`01_Accepted_20250825-202432.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def listToLinkedList(self, arr: list) -> Optional[ListNode]:
        if not arr:   # if list is empty, return None
            return None
        
        head = ListNode(arr[0])  # first element becomes head
        current = head
        for value in arr[1:]:    # loop through remaining elements
            current.next = ListNode(value)  # create new node
            current = current.next          # move forward
        return head
class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        result = []
        current = head
        while current:               # traverse node by node
            result.append(current.val)
            current = current.next   # move to next node
        del result[-n]
        return listToLinkedList(self,result)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-20"></a>

### 20. Valid Parentheses

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/valid-parentheses/)

**My approach:** Repeatedly erase matched brackets

**How I solved it:** I repeatedly remove the substrings (), \[\], and {} until no such pair remains. A correctly nested bracket string always contains an innermost adjacent pair; removing it leaves the same validity question on a shorter string. I accept only if the final string is empty.

**Time & space:** O(n²) worst-case time due to repeated full scans and replacements; O(n) peak space.

**Implementation note:** Deep nesting causes many passes. A stack would make the scan linear.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-26 19:12:36</summary>

`01_Accepted_20250426-191236.py`

```python
class Solution:
    def isValid(self, strs: str) -> bool:
        while "()" in strs or "[]" in strs or "{}" in strs:
            strs = strs.replace("()", "").replace("[]", "").replace("{}", "")
        return strs == ""

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-21"></a>

### 21. Merge Two Sorted Lists

**Easy** · C · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/merge-two-sorted-lists/)

**My approach:** Merge by comparing current heads

**How I solved it:** While both lists have nodes, I allocate a new node containing the smaller current value and advance that input pointer. I append each new node to the result tail. Once one list ends, I attach the unconsumed remainder of the other list directly. Choosing the smaller available head preserves sorted order.

**Time & space:** O(m+n) time and up to O(m+n) newly allocated nodes, with O(1) pointer bookkeeping.

**Implementation note:** The result mixes copied nodes with a shared input suffix. Allocation failure returns NULL without freeing nodes already allocated.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · C · 2025-03-11 20:42:54</summary>

`01_Accepted_20250311-204254.c`

```c
struct ListNode* mergeTwoLists(struct ListNode* list1, struct ListNode* list2) {
    struct ListNode *list = NULL;
    struct ListNode *tail = NULL;

    while (list1 != NULL && list2 != NULL) {
        struct ListNode *n = malloc(sizeof(struct ListNode));
        if (!n) {
            return NULL;
        }
        n->next = NULL;
        if (list1->val < list2->val) {
            n->val = list1->val;
            list1 = list1->next;
        } else {
            n->val = list2->val;
            list2 = list2->next;
        }
        if (list == NULL) {
            list = n;
            tail = n;
        } else {
            tail->next = n;
            tail = n;
        }
    }
    if (list1 != NULL) {
        if (tail != NULL) {
            tail->next = list1;
        } else {
            list = list1;
        }
    } else if (list2 != NULL) {
        if (tail != NULL) {
            tail->next = list2;
        } else {
            list = list2;
        }
    }
    return list;
}

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-28"></a>

### 28. Find the Index of the First Occurrence in a String

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/)

**My approach:** Built-in substring search

**How I solved it:** I first test whether needle occurs in haystack. If it does, I count occurrences and immediately return haystack.index(needle) from the first loop iteration; otherwise I return -1. The index method supplies the earliest occurrence, so the count and loop do not affect the answer.

**Time & space:** A conservative substring-search bound is O(H\*K) time and O(1) auxiliary space; actual built-in performance depends on Python's search implementation.

**Implementation note:** The count and loop are redundant: the current code always returns on their first iteration.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-07 20:44:28</summary>

`01_Accepted_20250307-204428.py`

```python
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if(needle in haystack):
            a=haystack.count(needle)
            for i in range(a):
                
                    index = haystack.index(needle)
                    return index
        else:
            return -1     
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-29"></a>

### 29. Divide Two Integers

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/divide-two-integers/)

**My approach:** Binary search over the quotient

**How I solved it:** I work with positive magnitudes and binary-search the largest candidate m satisfying m\*divisor \<= dividend. This monotone condition separates feasible quotients from quotients that are too large. I restore the sign using whether exactly one input is negative, then clamp the result; INT\_MIN divided by -1 is handled explicitly.

**Time & space:** O(log D) iterations and O(1) fixed-width auxiliary space, D=abs(dividend); Python big-integer costs are separate.

**Implementation note:** The implementation uses multiplication in its feasibility check, which conflicts with the problem's no-multiplication restriction.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-07-05 22:04:27</summary>

`01_Accepted_20250705-220427.py`

```python
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN, INT_MAX = -2**31, 2**31 - 1
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX
        sign=-1 if (dividend < 0) ^ (divisor < 0) else 1
        dvd, dvs = abs(dividend), abs(divisor)
        l, h, ans = 0, dvd, 0
        while l <= h:
            m = (l + h) >> 1 
            if m * dvs <= dvd:
                ans = m 
                l = m + 1 
            else:
                h = m - 1
        res = sign * ans
        return max(INT_MIN, min(INT_MAX, res))

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-33"></a>

### 33. Search in Rotated Sorted Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/search-in-rotated-sorted-array/)

**My approach:** Binary search using the sorted half

**How I solved it:** At each midpoint I first check for the target. Otherwise I determine whether the left half is sorted. If the target lies within that half's boundaries, I keep it; otherwise I search the other half. The symmetric rule applies when the right half is sorted. Distinct values let the boundaries identify a sorted half.

**Time & space:** O(log n) time and O(1) space.

**Implementation note:** The comparisons are tailored to the distinct-element version of this problem.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-19 18:31:31</summary>

`01_Accepted_20250819-183131.py`

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1
        
        while l <= r:
            mid = (l+r) // 2

            if target == nums[mid]:
                return mid
            if nums[l] <= nums[mid]:
                if target >= nums[l] and target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if target > nums[mid] and target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid -1
        return -1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-34"></a>

### 34. Find First and Last Position of Element in Sorted Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)

**My approach:** Binary search, then expand the duplicate run

**How I solved it:** I binary-search for any occurrence of the target. If none exists I return \[-1,-1\]. Once a match is found, I walk left and right while neighboring values equal the target. Sorted order guarantees all its occurrences form one continuous run.

**Time & space:** O(log n + k) time, where k is the number of matching entries; O(n) worst case and O(1) auxiliary space.

**Implementation note:** The expansion means this implementation does not meet the requested O(log n) worst-case bound.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-19 16:42:13</summary>

`01_Accepted_20250819-164213.py`

```python
class Solution:
    def searchRange(self, a: List[int], target: int) -> List[int]:
        l = 0
        h = len(a) - 1
        mid = -1
        while l <= h:
            mid = (l + h) // 2
            if a[mid] == target:
                break
            elif a[mid] > target:
                h = mid - 1
            else:
                l = mid + 1
        if mid == -1 or a[mid] != target: 
            return [-1, -1]

        k = mid
        n = [mid] 
        while k > 0 and a[k-1] == a[mid]:
            k -= 1
        n[0] = k 

        k = mid
        while k < len(a)-1 and a[k+1] == a[mid]: 
            k += 1
        n.append(k) 

        return n

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-35"></a>

### 35. Search Insert Position

**Easy** · C · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/search-insert-position/)

**My approach:** Binary search with two insertion strategies

**How I solved it:** Both submissions use binary search to return the index of an existing target. In Python, an unsuccessful search returns low, the boundary between smaller and larger values. The C version instead scans adjacent pairs to locate an insertion gap, with separate checks for insertion at the beginning or end.

**Time & space:** Python: O(log n) time and O(1) space. C: O(n) worst-case time because of the fallback scan, O(1) space.

**Implementation note:** Returning the final binary-search lower bound would remove the C fallback scan.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-07 21:07:19</summary>

`01_Accepted_20250307-210719.py`

```python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        high = len(nums) - 1
        low = 0
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return low

```

</details>

<details>
<summary>Version 02 · C · 2025-08-06 16:08:46</summary>

`02_Accepted_20250806-160846.c`

```c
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
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-36"></a>

### 36. Valid Sudoku

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/valid-sudoku/)

**My approach:** Check rows, columns, and explicit boxes

**How I solved it:** For each row I collect non-dot values in both a list and a set. A size difference exposes a repeated digit. I transpose the board to reuse the row check for columns, then run the same uniqueness idea on nine explicitly constructed 3x3 boxes. Every Sudoku restriction is checked independently.

**Time & space:** O(1) time and space for this hard-coded 9x9 board; it visits a fixed number of cells.

**Implementation note:** This validates existing entries only; it does not solve the Sudoku or prove a completion exists.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-21 14:14:03</summary>

`01_Accepted_20260321-141403.py`

```python
class Solution:
    def rowcheck(self,b):
        j=0
        k=0
        l=[]
        for i in b:
            m=set()
            l=[]
            for j in i:
                if j !=".":
                    l.append(j)
                    m.add(j)
                if(len(m)!=len(l)):
                    return False
        return True
    def boxcheck(self,b):
        l=[]
        m=set()
        for i in b:
            for j in i:
                if(j!="."):
                    l.append(j)
                    m.add(j)
                if(len(l)!=len(m)):
                        return False
        return True
    def isValidSudoku(self, b: List[List[str]]) -> bool:
        b1=[[b[0][0],b[0][1],b[0][2]],[b[1][0],b[1][1],b[1][2]],[b[2][0],b[2][1],b[2][2]]]
        b2=[[b[0][3],b[0][4],b[0][5]],[b[1][3],b[1][4],b[1][5]],[b[2][3],b[2][4],b[2][5]]]
        b3=[[b[0][6],b[0][7],b[0][8]],[b[1][6],b[1][7],b[1][8]],[b[2][6],b[2][7],b[2][8]]]
        b4=[[b[3][0],b[3][1],b[3][2]],[b[4][0],b[4][1],b[4][2]],[b[5][0],b[5][1],b[5][2]]]
        b5=[[b[3][3],b[3][4],b[3][5]],[b[4][3],b[4][4],b[4][5]],[b[5][3],b[5][4],b[5][5]]]
        b6=[[b[3][6],b[3][7],b[3][8]],[b[4][6],b[4][7],b[4][8]],[b[5][6],b[5][7],b[5][8]]]
        b7=[[b[6][0],b[6][1],b[6][2]],[b[7][0],b[7][1],b[7][2]],[b[8][0],b[8][1],b[8][2]]]
        b8=[[b[6][3],b[6][4],b[6][5]],[b[7][3],b[7][4],b[7][5]],[b[8][3],b[8][4],b[8][5]]]
        b9=[[b[6][6],b[6][7],b[6][8]],[b[7][6],b[7][7],b[7][8]],[b[8][6],b[8][7],b[8][8]]]
        c=self.rowcheck(b)
        if(c==False):
            return False
        t = list(map(list, zip(*b)))
        d=self.rowcheck(t)
        if(d==False):
            return False
        e1=self.boxcheck(b1)
        if(e1==False):
            return False
        e2=self.boxcheck(b2)
        if(e2==False):
            return False
        e3=self.boxcheck(b3)
        if(e3==False):
            return False
        e4=self.boxcheck(b4)
        if(e4==False):
            return False
        e5=self.boxcheck(b5)
        if(e5==False):
            return False
        e6=self.boxcheck(b6)
        if(e6==False):
            return False
        e7=self.boxcheck(b7)
        if(e7==False):
            return False
        e8=self.boxcheck(b8)
        if(e8==False):
            return False
        e9=self.boxcheck(b9)
        if(e9==False):
            return False
        return c and d and e1 and e2 and e3 and e4 and e5 and e6 and e7 and e8 and e9

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-40"></a>

### 40. Combination Sum II

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/combination-sum-ii/)

**My approach:** Backtrack over value frequencies

**How I solved it:** I count how many times each candidate value up to target occurs. At each recursion level I choose a value and try using 1 through its feasible maximum number of copies. I subtract their contribution, recurse only on larger values, and undo the additions afterward. Reaching remaining target zero records a copy of the current combination.

**Time & space:** Exponential worst-case search; a loose bound is O(n + T²\*2^n + output size). O(T) working storage plus output, T=target.

**Implementation note:** Increasing the next value avoids permutation duplicates, while the frequency bound prevents using a candidate more often than supplied.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-24 17:32:18</summary>

`01_Accepted_20260824-173218.py`

```python
class Solution:

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        l=[0]*(target+1)

        for i in candidates:
            if(i<=target):
                l[i]+=1

        so=[]

        def solve(start, target, curr):
            if(target==0):
                so.append(curr[:])
                return

            for i in range(start,target+1):
                if(l[i]>0 and i<=target):
                    m=min(l[i],target//i)

                    for j in range(1,m+1):
                        curr.extend([i]*j)

                        solve(i+1,target-i*j,curr)

                        for k in range(j):
                            curr.pop()

        solve(1,target,[])

        return so
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-41"></a>

### 41. First Missing Positive

**Hard** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/first-missing-positive/)

**My approach:** Presence array indexed by positive value

**How I solved it:** I filter positive values into newn, handle cases where 1 is absent, then allocate a frequency array up to the largest retained value. Scanning that array from 1 returns the first zero count; if every positive position is present, I return the maximum plus one.

**Time & space:** O(n+M) time and O(n+M) space, M=largest retained positive value.

**Implementation note:** This is not the requested constant-space algorithm and can allocate an enormous array for a large value. The hard-coded upper filter is also not a general presence test.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 14:26:37</summary>

`01_Accepted_20260329-142637.py`

```python
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        if len(nums)==1:
            if(nums[0]==0):
                return 1
            elif(nums[0]==1):
                return 2
            else:
                return 1
        newn=[]
        for i in nums:
            if(i>0 and i<2147483645):
                newn.append(i)
        if(len(newn)==0 ):
            return 1
        if(min(newn)>1):
            return 1
        l=[0]*(max(newn)+1)
        for i in newn:
            l[i]+=1
        for i in range(len(l)):
            if(l[i]==0 and i!=0):
                return i
        return max(newn)+1

            
        
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-43"></a>

### 43. Multiply Strings

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/multiply-strings/)

**My approach:** Build whole integers from decimal strings

**How I solved it:** I scan each character and manually update its whole-number value using value\*10+digit. After parsing both strings, I multiply the Python integers and convert the product back to text. Decimal positional notation makes the accumulation correct.

**Time & space:** O(m+n) parsing iterations plus arbitrary-precision parsing, multiplication, and formatting costs; storage grows with m+n digits.

**Implementation note:** Although characters are parsed manually, the code still converts the complete inputs into big integers, contrary to the problem's intended restriction.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-26 19:20:28</summary>

`01_Accepted_20250426-192028.py`

```python
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        n1=0
        n2=0
        for i in num1:
            if(i=="1"):
                n1=n1*10+1
            if(i=="2"):
                n1=n1*10+2
            if(i=="3"):
                n1=n1*10+3
            if(i=="4"):
                n1=n1*10+4
            if(i=="5"):
                n1=n1*10+5
            if(i=="6"):
                n1=n1*10+6
            if(i=="7"):
                n1=n1*10+7
            if(i=="8"):
                n1=n1*10+8
            if(i=="9"):
                n1=n1*10+9
            if(i=="0"):
                n1=n1*10+0
        for i in num2:
            if(i=="1"):
                n2=n2*10+1
            if(i=="2"):
                n2=n2*10+2
            if(i=="3"):
                n2=n2*10+3
            if(i=="4"):
                n2=n2*10+4
            if(i=="5"):
                n2=n2*10+5
            if(i=="6"):
                n2=n2*10+6
            if(i=="7"):
                n2=n2*10+7
            if(i=="8"):
                n2=n2*10+8
            if(i=="9"):
                n2=n2*10+9
            if(i=="0"):
                n2=n2*10+0
        return(str(n1*n2))
                
            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-48"></a>

### 48. Rotate Image

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/rotate-image/)

**My approach:** Transpose and reverse each row

**How I solved it:** I swap cells across the main diagonal, visiting only j\>i so each pair is swapped once. I then reverse every row. Transposition sends (r,c) to (c,r), and row reversal sends it to (c,n-1-r), exactly the position under a clockwise 90-degree rotation.

**Time & space:** O(n²) time and O(1) auxiliary space for an n-by-n matrix.

**Implementation note:** The input matrix is changed in place.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-19 14:42:54</summary>

`01_Accepted_20260119-144254.py`

```python
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for i in range(n):
            matrix[i].reverse()

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-49"></a>

### 49. Group Anagrams

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/group-anagrams/)

**My approach:** Sorted signatures with pairwise grouping

**How I solved it:** I sort the letters of each word to create a signature. For every unvisited word, I scan later signatures and collect those that match, marking their indices visited. Anagrams have the same sorted letters, so equal signatures define a group.

**Time & space:** O(n\*k log k + n²\*k) worst-case time and O(n\*k) signature storage, k=max word length.

**Implementation note:** This uses pairwise signature comparisons, not a hash map from signature to group.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-04 14:39:19</summary>

`01_Accepted_20250904-143919.py`

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a = ["".join(sorted(i)) for i in strs]
        k=[]
        visited=set()
        for i in range(len(a)):
            if i in visited:
                continue
            group=[strs[i]]
            visited.add(i)
            for j in range(i+1,len(a)):
                if a[i]==a[j]:
                    group.append(strs[j])
                    visited.add(j)
            k.append(group)
        return k
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-50"></a>

### 50. Pow(x, n)

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/powx-n/)

**My approach:** Built-in exponentiation

**How I solved it:** I return x\*\*n directly. Python's numeric implementation computes the power and handles a negative exponent by producing the reciprocal power. There is no custom repeated-squaring loop in this submission.

**Time & space:** One Python-level expression; runtime cost depends on the floating-point power implementation. Fixed-size float inputs/result use O(1) Python-level auxiliary storage.

**Implementation note:** Do not describe this submission as an implemented binary-exponentiation algorithm; that would explain code that is not present.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-07-05 22:07:32</summary>

`01_Accepted_20250705-220732.py`

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
            return x**n
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-53"></a>

### 53. Maximum Subarray

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-subarray/)

**My approach:** Kadane's running best subarray

**How I solved it:** I keep csum for a subarray ending at the current position and msum for the best sum seen. Before adding the next value, I discard a negative csum because it would only reduce any future subarray. Updating msum after adding each element also handles an all-negative array.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The initial best value -2147483648 relies on the problem's numeric bounds.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-02 23:39:42</summary>

`01_Accepted_20260802-233942.py`

```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        csum=0
        msum=-2147483648
        for i in nums:
            if(csum<0):
                csum=0
            csum+=i
            msum=max(msum,csum)
        return msum

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-58"></a>

### 58. Length of Last Word

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/length-of-last-word/)

**My approach:** Split on whitespace

**How I solved it:** I split the string into words and return the length of the last word. Python split without a separator ignores leading/trailing whitespace and collapses repeated whitespace, so the final token is the final word. The first version calls strip first; the later version correctly omits that unnecessary step.

**Time & space:** O(n) time and O(n) space for the tokens.

**Implementation note:** The problem guarantees at least one word, which makes words\[-1\] valid.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-07 21:26:14</summary>

`01_Accepted_20250307-212614.py`

```python
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.strip()
        words = s.split()
        return len(words[-1])

```

</details>

<details>
<summary>Version 02 · Python · 2025-04-26 19:33:00</summary>

`02_Accepted_20250426-193300.py`

```python
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        r = s.split()
        return len(r[-1])
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-61"></a>

### 61. Rotate List

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/rotate-list/)

**My approach:** Make a cycle, choose a start, and copy

**How I solved it:** I count the nodes and link the old tail to the head, forming a cycle. I reduce k modulo the length, advance length-k steps to the desired new head, and copy exactly length values into a fresh list. Following the cycle gives the rotated order without needing array storage.

**Time & space:** O(L) time, O(1) bookkeeping, and O(L) result nodes.

**Implementation note:** The original input is left cyclic because the temporary tail-to-head link is never broken. The returned copied list is acyclic.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-08 22:46:03</summary>

`01_Accepted_20260808-224603.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        s=head
        i=0
        if not head:
            return head

        while(head.next):
            i+=1
            head=head.next
        head.next=s
        k=k%(i+1)
        t=i+1
        j=t-k
        for i in range(j):
            s=s.next
        dummy = ListNode()
        curr = dummy
        temp = s

        for i in range(t):
            curr.next = ListNode(temp.val)
            curr = curr.next
            temp = temp.next

        ans = dummy.next
        return ans
                
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-66"></a>

### 66. Plus One

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/plus-one/)

**My approach:** Propagate a carry from the last digit

**How I solved it:** I move right to left. A digit below 9 can be incremented immediately, ending the operation. A 9 becomes 0 and passes the carry left. If every digit was 9, I prepend 1 to the zeroed digits. This is ordinary decimal addition of one.

**Time & space:** O(n) worst-case time; O(1) auxiliary space unless a new O(n) result list is needed for all nines.

**Implementation note:** The original digit list is modified.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-07 21:46:45</summary>

`01_Accepted_20250307-214645.py`

```python
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        for i in range(n - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            else:
                digits[i] = 0
        return [1] + digits

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-67"></a>

### 67. Add Binary

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/add-binary/)

**My approach:** Parse, add, and format binary integers

**How I solved it:** I convert both binary strings with int(text,2), add their values, then use bin and remove its 0b prefix. Binary parsing and formatting preserve positional values, so the result is the binary representation of their sum.

**Time & space:** O(m+n) bit-length work and O(m+n) storage for the big integers and output.

**Implementation note:** This relies on Python arbitrary-precision integers rather than manually simulating binary carry.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-08 09:18:04</summary>

`01_Accepted_20250308-091804.py`

```python
class Solution:
    def addBinary(self, a: str, b: str) -> str:
        c=int(a, 2)
        d=int(b, 2)
        e=c+d
        return bin(e)[2:]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-69"></a>

### 69. Sqrt(x)

**Easy** · C · C++ · Python · 3 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/sqrtx/)

**My approach:** Binary search for the floor square root

**How I solved it:** I search candidates from 0 to x. If mid squared is below x I move the lower bound up; if it is above x I move the upper bound down. An exact square returns immediately. Otherwise the final high is the largest value whose square does not exceed x. All three languages follow this logic.

**Time & space:** O(log(x+1)) time and O(1) auxiliary space for bounded integers.

**Implementation note:** C/C++ cast to long long before multiplication, avoiding 32-bit overflow in mid\*mid.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-07-02 20:26:08</summary>

`01_Accepted_20250702-202608.py`

```python
class Solution:
    def mySqrt(self, x: int) -> int:
        l=0
        h=x
        while(l<=h):
            mid=(h+l)//2
            if(mid*mid<x):
                l=mid+1
            elif(mid*mid==x):
                return int(mid)
            else:
                h=mid-1
        return (int)(h)
            
```

</details>

<details>
<summary>Version 02 · C++ · 2025-07-02 20:32:45</summary>

`02_Accepted_20250702-203245.cpp`

```cpp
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
```

</details>

<details>
<summary>Version 03 · C · 2025-07-02 21:06:05</summary>

`03_Accepted_20250702-210605.c`

```c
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
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-73"></a>

### 73. Set Matrix Zeroes

**Medium** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/set-matrix-zeroes/)

**My approach:** Record original zeroes, then clear their lines

**How I solved it:** I first store every original zero coordinate in a set. Only after that scan do I set each recorded cell's entire row and column to zero. Separating discovery from modification prevents newly written zeroes from incorrectly triggering more rows and columns. The second submission removes unused helper code.

**Time & space:** O(m\*n + z\*(m+n)) time and O(z) space, z=number of original zero cells.

**Implementation note:** Repeated zeroes in a row still cause repeated clearing work; this is not the constant-space marker technique.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-05 15:16:27</summary>

`01_Accepted_20260805-151627.py`

```python
class Solution:

    def setZeroes(self, matrix: List[List[int]]) -> None:
        def setr(m):
            for i in range(len(matrix[m])):
                matrix[m][i] = 0

        def setc(n):
            for i in range(len(matrix)):
                matrix[i][n] = 0

        def check(m, n, k):
            if (m, n) in k:
                return False
            return True

        """
        Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])
        k = set()
        o=set()
        for i in range(m):
            for j in range(n):
                if matrix[i][j]==0:
                    o.add((i,j))
        for i in o:
            setr(i[0])
            setc(i[1])
```

</details>

<details>
<summary>Version 02 · Python · 2026-08-05 15:23:14</summary>

`02_Accepted_20260805-152314.py`

```python
class Solution:

    def setZeroes(self, matrix: List[List[int]]) -> None:
        def setr(m):
            for i in range(len(matrix[m])):
                matrix[m][i] = 0

        def setc(n):
            for i in range(len(matrix)):
                matrix[i][n] = 0
        m = len(matrix)
        n = len(matrix[0])
        o=set()
        for i in range(m):
            for j in range(n):
                if matrix[i][j]==0:
                    o.add((i,j))
        for i in o:
            setr(i[0])
            setc(i[1])
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-75"></a>

### 75. Sort Colors

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sort-colors/)

**My approach:** Count colors and rebuild the array

**How I solved it:** I count how many 0s, 1s, and 2s appear. I create the required blocks of zeroes, ones, and twos, concatenate them, and assign the result through nums\[:\]. Counts preserve every value while block order makes the array sorted.

**Time & space:** O(n) time and O(n) temporary space.

**Implementation note:** Slice assignment changes the original list, but the construction is not a constant-extra-space Dutch national flag algorithm.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-11 09:52:45</summary>

`01_Accepted_20260111-095245.py`

```python
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        z,o,t=0,0,0
        for i in nums:
            if(i==0):
                z+=1
            elif(i==1):
                o+=1
            else:
                t+=1
        nums[:]=[0]*z+[1]*o+[2]*t
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-81"></a>

### 81. Search in Rotated Sorted Array II

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/)

**My approach:** Linear membership test

**How I solved it:** I return whether target is in the list. Python's list membership checks elements until a match is found or the list ends. This naturally handles duplicates and rotation because it makes no assumption about order.

**Time & space:** O(n) worst-case time and O(1) space.

**Implementation note:** This is a linear scan, despite the problem involving a rotated sorted array.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-02-23 01:57:07</summary>

`01_Accepted_20260223-015707.py`

```python
class Solution:
    def search(self, a: List[int], target: int) -> bool:
        if(target in a):
            return True
        else:
            return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-82"></a>

### 82. Remove Duplicates from Sorted List II

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/)

**My approach:** Count values and rebuild only unique entries

**How I solved it:** I copy the linked-list values into an array and count them with Counter. I retain a value only when its total frequency is one, then build a new linked list. Filtering in original order preserves sorted order while deleting every occurrence of duplicated values.

**Time & space:** O(L) expected time and O(L) working/output space.

**Implementation note:** This removes all nodes having repeated values, unlike the version that keeps one representative of each value.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-25 22:06:29</summary>

`01_Accepted_20250825-220629.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def listToLinkedList(arr: list) -> Optional[ListNode]:
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for value in arr[1:]:
        current.next = ListNode(value)
        current = current.next
    return head

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Convert Linked List -> Python List
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next

        # Keep only numbers that appear once
        from collections import Counter
        freq = Counter(result)
        rlist = [x for x in result if freq[x] == 1]

        # Convert back to Linked List
        return listToLinkedList(rlist)

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-83"></a>

### 83. Remove Duplicates from Sorted List

**Easy** · C · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/remove-duplicates-from-sorted-list/)

**My approach:** Unlink adjacent duplicates in place

**How I solved it:** I walk a sorted linked list with current. When the next node has the same value, I bypass and free that next node without advancing current. Otherwise I move forward. Equal values are adjacent in sorted order, and repeatedly checking the same node removes a whole duplicate run.

**Time & space:** O(L) time and O(1) auxiliary space.

**Implementation note:** The C implementation frees removed nodes and keeps one node per distinct value.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · C · 2025-08-12 22:49:35</summary>

`01_Accepted_20250812-224935.c`

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* deleteDuplicates(struct ListNode* head) {
    if(head==NULL || head->next==NULL)
    {
        return head;
    }
    struct ListNode* current = head;
    while(current->next!=NULL){
        if(current->val==current->next->val){
            struct ListNode* temp;
            temp=current->next;
            current->next=current->next->next;
            free(temp);
        }
        else{
            current=current->next;
        }
    }
    return head;
}
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-94"></a>

### 94. Binary Tree Inorder Traversal

**Easy** · C++ · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/binary-tree-inorder-traversal/)

**My approach:** Recursive inorder traversal

**How I solved it:** I recursively visit the left subtree, append the current node's value, and visit the right subtree. A null pointer contributes nothing. Passing one result vector by reference lets all recursive calls append to the same ordered output.

**Time & space:** O(n) time; O(h) recursion space plus O(n) output, h=tree height.

**Implementation note:** Inorder is left → node → right; on a BST it also yields sorted values.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · C++ · 2025-08-06 06:51:36</summary>

`01_Accepted_20250806-065136.cpp`

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    void inorder(TreeNode* root, vector<int>& result) {
        if (!root) return;

        inorder(root->left, result);       // Visit left
        result.push_back(root->val);       // Visit node
        inorder(root->right, result);      // Visit right
    }

    vector<int> inorderTraversal(TreeNode* root) {
        vector<int> result;
        inorder(root, result);
        return result;
    }
};
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-95"></a>

### 95. Unique Binary Search Trees II

**Medium** · C++ · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/unique-binary-search-trees-ii/)

**My approach:** Enumerate every root and subtree combination

**How I solved it:** For a value interval I try each value as the root. I recursively generate every possible left tree from smaller values and every right tree from larger values, then combine every left/right pair with a new root. An empty interval contributes one null subtree, allowing leaf construction.

**Time & space:** Exponential output growth; O(n\*C\_n) is a conservative output-sensitive upper bound for time/storage, C\_n=the nth Catalan number. Recursion depth is O(n).

**Implementation note:** The implementation reuses subtree pointers across generated roots rather than deep-copying every tree; callers must account for shared subtrees.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · C++ · 2025-08-06 06:55:13</summary>

`01_Accepted_20250806-065513.cpp`

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    vector<TreeNode*> generateTrees(int n) {
        if (n == 0) return {};
        return buildTrees(1, n);
    }

private:
    vector<TreeNode*> buildTrees(int start, int end) {
        vector<TreeNode*> result;

        if (start > end) {
            result.push_back(nullptr); // empty tree
            return result;
        }

        for (int i = start; i <= end; ++i) {
            vector<TreeNode*> leftSubtrees = buildTrees(start, i - 1);
            vector<TreeNode*> rightSubtrees = buildTrees(i + 1, end);

            // Combine left and right with root i
            for (TreeNode* left : leftSubtrees) {
                for (TreeNode* right : rightSubtrees) {
                    TreeNode* root = new TreeNode(i);
                    root->left = left;
                    root->right = right;
                    result.push_back(root);
                }
            }
        }

        return result;
    }
};
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-96"></a>

### 96. Unique Binary Search Trees

**Medium** · C · C++ · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/unique-binary-search-trees/)

**My approach:** Catalan dynamic programming

**How I solved it:** dp\[k\] counts BST shapes using k ordered values. For each possible root, the left side has root-1 nodes and the right has k-root. Their choices are independent, so I multiply the two counts and sum over roots. dp\[0\]=1 makes an empty subtree a valid choice. C and C++ implement the same recurrence.

**Time & space:** O(n²) time and O(n) space.

**Implementation note:** The initialization dp\[1\] assumes the problem's n\>=1 constraint.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · C++ · 2025-08-06 06:57:09</summary>

`01_Accepted_20250806-065709.cpp`

```cpp
class Solution {
public:
    int numTrees(int n) {
        vector<int> dp(n + 1, 0);
        dp[0] = 1;  // empty tree
        dp[1] = 1;  // one node

        for (int nodes = 2; nodes <= n; ++nodes) {
            for (int root = 1; root <= nodes; ++root) {
                int left = root - 1;
                int right = nodes - root;
                dp[nodes] += dp[left] * dp[right];
            }
        }

        return dp[n];
    }
};

```

</details>

<details>
<summary>Version 02 · C · 2025-08-06 06:58:24</summary>

`02_Accepted_20250806-065824.c`

```c
int numTrees(int n) {
    int dp[n + 1];
    dp[0] = 1; // Empty tree
    dp[1] = 1; // One node

    for (int nodes = 2; nodes <= n; nodes++) {
        dp[nodes] = 0;
        for (int root = 1; root <= nodes; root++) {
            int left = root - 1;
            int right = nodes - root;
            dp[nodes] += dp[left] * dp[right];
        }
    }

    return dp[n];
}
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-98"></a>

### 98. Validate Binary Search Tree

**Medium** · C · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/validate-binary-search-tree/)

**My approach:** Recursive open value bounds

**How I solved it:** I pass each node a strict allowed interval. A node outside that interval invalidates the tree. Its left subtree receives the node value as a new upper bound, and its right subtree receives it as a new lower bound. This checks every ancestor constraint, not just the parent-child comparison.

**Time & space:** O(n) time and O(h) stack space.

**Implementation note:** The use of long bounds assumes LONG\_MIN/LONG\_MAX extend beyond int values, as on the judge's Linux platform.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · C · 2025-08-06 15:48:15</summary>

`01_Accepted_20250806-154815.c`

```c
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */
bool validate(struct TreeNode* node, long min, long max) {
    if (node == NULL)
        return true;
    
    if (node->val <= min || node->val >= max)
        return false;
    
    return validate(node->left, min, node->val) &&
           validate(node->right, node->val, max);
}

bool isValidBST(struct TreeNode* root) {
    return validate(root, LONG_MIN, LONG_MAX);
}
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-100"></a>

### 100. Same Tree

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/same-tree/)

**My approach:** Compare corresponding tree nodes

**How I solved it:** Two null nodes match. If only one is null, the shapes differ; if their values differ, the trees differ. Otherwise I recursively require both left children and both right children to match. This checks structure and values together.

**Time & space:** O(n) worst-case time for corresponding nodes visited and O(h) recursion space.

**Implementation note:** The and expression can stop early after finding a mismatch.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-12-23 14:53:33</summary>

`01_Accepted_20251223-145333.py`

```python
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-104"></a>

### 104. Maximum Depth of Binary Tree

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-depth-of-binary-tree/)

**My approach:** Depth from child depths

**How I solved it:** An empty tree has depth zero. For a real node, I recursively compute the left and right depths and return one plus the larger one. Every root-to-leaf path starts at the current node and continues into one of its children. Both submissions use this same recurrence.

**Time & space:** O(n) time and O(h) recursion space.

**Implementation note:** A skewed tree can use O(n) stack depth.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-12-23 14:49:01</summary>

`01_Accepted_20251223-144901.py`

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
                if root is None:
                    return 0

                left_depth = self.maxDepth(root.left)
                right_depth = self.maxDepth(root.right)

                return 1 + max(left_depth, right_depth)
```

</details>

<details>
<summary>Version 02 · Python · 2025-12-23 14:49:38</summary>

`02_Accepted_20251223-144938.py`

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
                if not root:
                    return 0
                return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-111"></a>

### 111. Minimum Depth of Binary Tree

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-depth-of-binary-tree/)

**My approach:** Minimum depth with missing-child handling

**How I solved it:** I return zero for an empty tree and one for a leaf. If only one child exists, I must follow that child; an absent child is not a route to a leaf. Only when both children exist do I take one plus their minimum depth.

**Time & space:** O(n) time and O(h) recursion space.

**Implementation note:** The one-child cases prevent the common error of treating a missing branch as a zero-length answer.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-12-23 15:03:06</summary>

`01_Accepted_20251223-150306.py`

```python
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        if not root.left and not root.right:
            return 1
        if not root.left:
            return 1+self.minDepth(root.right)
        if not root.right:
            return 1+self.minDepth(root.left)
        return 1+min(self.minDepth(root.left),self.minDepth(root.right))

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-114"></a>

### 114. Flatten Binary Tree to Linked List

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/)

**My approach:** Flatten children and splice the left chain

**How I solved it:** I flatten the left and right subtrees recursively. I save the flattened right subtree, move the left chain onto root.right, clear root.left, then walk to the end of that chain and append the saved right chain. This produces preorder: root, left subtree, right subtree.

**Time & space:** O(n²) worst-case time because tail scans can repeat; O(h) recursion space.

**Implementation note:** The input nodes are rewired in place; repeated tail searches are the main performance trade-off.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-06 23:31:09</summary>

`01_Accepted_20251006-233109.py`

```python
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        if not root:
            return
        self.flatten(root.left)
        self.flatten(root.right)
        temp = root.right
        root.right = root.left
        root.left = None
        curr = root
        while curr.right:
            curr = curr.right
        curr.right = temp

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-118"></a>

### 118. Pascal's Triangle

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/pascals-triangle/)

**My approach:** Build Pascal rows from adjacent parents

**How I solved it:** I start with \[1\] and \[1,1\], returning early for one or two rows. Every later row starts and ends with 1; its interior entries add the two neighboring values from the previous row. That recurrence counts the two ways to arrive at each Pascal-triangle position.

**Time & space:** O(r²) time and O(r²) output storage, r=numRows; O(r) current-row storage.

**Implementation note:** The final result contains r\*(r+1)/2 values.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-12 01:08:09</summary>

`01_Accepted_20250312-010809.py`

```python
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        m = 1
        k = [[1], [1, 1]]
        if numRows == 1:
            return ([k[0]])
        elif numRows == 2:
            return (k)
        else:
            for i in range(2, numRows):
                row = [1]
                for j in range(1, i):
                    row.append(k[i-1][j-1] + k[i-1][j])
                row.append(1)
                k.append(row)
            return(k) 


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-121"></a>

### 121. Best Time to Buy and Sell Stock

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

**My approach:** Track the cheapest earlier purchase

**How I solved it:** I scan prices while keeping the minimum price seen and the best profit. A new minimum becomes the cheapest buying opportunity; otherwise I compare selling now against the best profit so far. The buy price always comes from the current or an earlier day, so the transaction order is valid.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** Starting profit at zero permits making no transaction when prices only fall.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-12 01:36:31</summary>

`01_Accepted_20250312-013631.py`

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        min_price = float('inf')
        max_profit = 0
        
        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price
        
        return max_profit

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-125"></a>

### 125. Valid Palindrome

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/valid-palindrome/)

**My approach:** Normalize and compare reversed characters

**How I solved it:** I keep only alphanumeric characters, convert them to lowercase, and compare that list with its reversal. Removing punctuation and case differences implements the problem's comparison rules; equality then checks symmetry.

**Time & space:** O(n) time and O(n) space.

**Implementation note:** An empty normalized list is correctly treated as a palindrome.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-12 02:26:02</summary>

`01_Accepted_20250312-022602.py`

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        k = []
        for char in s:
            if char.isalnum():
                k.append(char.lower())
        g=k[::-1]
        if(g==k):
            return( True)
        else:
            return( False)

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-136"></a>

### 136. Single Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/single-number/)

**My approach:** Repeated frequency checks

**How I solved it:** For each number I call nums.count and return the first value whose total frequency is one. The problem guarantees exactly one such value, so this eventually identifies it.

**Time & space:** O(n²) worst-case time and O(1) auxiliary space.

**Implementation note:** This does not use the linear-time, constant-space XOR approach requested by the problem.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-12 02:28:12</summary>

`01_Accepted_20250312-022812.py`

```python
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        for i in nums:
            if nums.count(i)==1:
                return i
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-141"></a>

### 141. Linked List Cycle

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/linked-list-cycle/)

**My approach:** Visited nodes, then fast/slow pointers

**How I solved it:** The first version stores visited node objects and detects a cycle when a node repeats. The second advances slow by one link and fast by two; in a cycle their relative gap eventually closes, while an acyclic list makes fast reach the end.

**Time & space:** First: O(n) expected time and O(n) space. Second: O(n) time and O(1) space.

**Implementation note:** The first version falls off the function on an acyclic list, returning None rather than explicit False. The later version fixes this behavior.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-11 08:44:36</summary>

`01_Accepted_20250911-084436.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited = set()
        current = head
        while current:
            if current in visited:
                return True
            visited.add(current)
            current=current.next
```

</details>

<details>
<summary>Version 02 · Python · 2025-09-11 08:52:20</summary>

`02_Accepted_20250911-085220.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow=head
        fast=head
        while(fast!=None and fast.next!=None):
            fast=fast.next.next
            slow=slow.next
            if(fast==slow):
                return True
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-148"></a>

### 148. Sort List

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sort-list/)

**My approach:** Sort an array copy of list values

**How I solved it:** I collect the linked-list values, sort the array, and create a new linked list in that order. Array sorting places all values correctly; rebuilding preserves their multiplicities.

**Time & space:** O(n log n) time and O(n) working/output space.

**Implementation note:** This is not an in-place linked-list merge sort and does not satisfy the constant-memory follow-up.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-25 22:22:07</summary>

`01_Accepted_20250825-222207.py`

```python
def listToLinkedList(arr: list) -> Optional[ListNode]:
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for value in arr[1:]:
        current.next = ListNode(value)
        current = current.next
    return head

class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        result.sort()
        return listToLinkedList(result)

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-150"></a>

### 150. Evaluate Reverse Polish Notation

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/evaluate-reverse-polish-notation/)

**My approach:** Evaluate postfix tokens with a stack

**How I solved it:** I push operands onto a stack. An operator pops the right operand first and the left operand second, evaluates left operator right, then pushes the result. Each completed subexpression therefore becomes one stack value. int(left/right) truncates division toward zero.

**Time & space:** O(t) token operations and O(t) stack space under bounded-number assumptions.

**Implementation note:** Division temporarily uses floating point; it is appropriate for the stated small integer bounds but not arbitrary-size exact integers.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-14 23:18:12</summary>

`01_Accepted_20260114-231812.py`

```python
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        if len(tokens)==1:
            return int(tokens[0])
        for i in tokens:
            if i not in "+-*/":
                stack.append(i)
            else:
                a = stack.pop()
                b = stack.pop()
                if i == "+":
                    stack.append(int(b) + int(a))
                elif i == "-":
                    stack.append(int(b) - int(a))
                elif i == "*":
                    stack.append(int(b) * int(a))
                else:
                    stack.append(int(int(b) / int(a)))
        return stack[-1]

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-151"></a>

### 151. Reverse Words in a String

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-words-in-a-string/)

**My approach:** Split, reverse word order, and concatenate

**How I solved it:** I split on whitespace, reverse the word list, and append words with one separating space. Splitting removes surplus whitespace, while reversing the list changes word order without reversing letters inside a word.

**Time & space:** O(n²) conservative time from repeated string concatenation; O(n) space.

**Implementation note:** Using a single join would avoid repeated construction of growing strings.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-12-10 11:44:56</summary>

`01_Accepted_20251210-114456.py`

```python
class Solution:
    def reverseWords(self, s: str) -> str:
        a=s.split()
        s=""
        a,j=a[::-1],0
        for i in a:
            if(j==0):
                s=s+i
                j=j+1
                continue
            s=s+" "+i
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-153"></a>

### 153. Find Minimum in Rotated Sorted Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)

**My approach:** Binary search relative to the right endpoint

**How I solved it:** I compare the midpoint value with the rightmost value. If it is larger, the rotation minimum must lie strictly to the right; otherwise the midpoint can still be the minimum, so I retain it as the new right boundary. When both bounds meet, they identify the minimum.

**Time & space:** O(log n) time and O(1) space.

**Implementation note:** The boundary rule depends on the distinct-value constraint.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-19 18:56:28</summary>

`01_Accepted_20250819-185628.py`

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        while l < r:
            mid = (l+r) // 2
            if nums[mid] > nums[r]:
                l=mid+1
            else:
                    r = mid
        return nums[l]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-160"></a>

### 160. Intersection of Two Linked Lists

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/intersection-of-two-linked-lists/)

**My approach:** Store node identities from the first list

**How I solved it:** I put every node object from list A into a set, then scan list B. The first node also present in that set is the intersection because intersection means sharing the same node object, not merely equal values. If none is shared, I return None.

**Time & space:** O(m+n) expected time and O(m) auxiliary space.

**Implementation note:** Submission 02 adds an atexit hook writing '0' to display\_runtime.txt. It has no algorithmic benefit and should be removed before presenting a clean portfolio version; originals are preserved.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-11 17:14:14</summary>

`01_Accepted_20250911-171414.py`

```python

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        a=set()
        c=headA
        while c:
            a.add(c)
            c=c.next 
        c=headB 
        while c: 
            if c in a: 
                return c 
            c=c.next
        return None
```

</details>

<details>
<summary>Version 02 · Python · 2025-09-11 17:15:23</summary>

`02_Accepted_20250911-171523.py`

```python

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        __import__("atexit").register(lambda: open("display_runtime.txt",'w').write('0'))
        a=set()
        c=headA
        while c:
            a.add(c)
            c=c.next 
        c=headB 
        while c: 
            if c in a: 
                return c 
            c=c.next
        return None
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-162"></a>

### 162. Find Peak Element

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-peak-element/)

**My approach:** Scan interior peaks, then use the global maximum

**How I solved it:** I handle arrays of size one or two directly. For longer arrays I inspect candidate positions from both ends toward the center. If neither scan finds a local peak before they meet, I return the index of the global maximum. With unequal adjacent values, a global maximum is a valid peak, including endpoints.

**Time & space:** O(n) time and O(1) auxiliary space.

**Implementation note:** The final max and index are linear scans, so this does not meet the requested logarithmic-time solution.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-02-23 02:08:15</summary>

`01_Accepted_20260223-020815.py`

```python
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        b=1
        l=len(nums)-2
        if(len(nums)==1):
            return 0
        if(len(nums)==2):
            if(nums[1]>nums[0]):
                return 1
            return 0
        if(len(nums)>2):
            while(True):
                if(nums[b]>nums[b-1] and nums[b]>nums[b+1]):
                    return b
                if(nums[l]>nums[l-1] and nums[l]>nums[l+1]):
                    return l
                b+=1
                l-=1
                if(b>=l):
                    return nums.index(max(nums))

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-166"></a>

### 166. Fraction to Recurring Decimal

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/fraction-to-recurring-decimal/)

**My approach:** Long division with remainder positions

**How I solved it:** I separate the sign and integer part, then repeatedly multiply the remainder by 10 to generate a decimal digit. Before generating a digit I record where that remainder occurred. If it repeats, all following digits repeat too, so I enclose the suffix from its first occurrence in parentheses.

**Time & space:** O(D) division steps and O(D) space; repeated string concatenation gives an O(D²) conservative string-work bound. D is the number of generated digits.

**Implementation note:** A zero remainder produces a terminating decimal; exact integer quotients return immediately.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-20 23:18:47</summary>

`01_Accepted_20260120-231847.py`

```python
class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator % denominator == 0:
            return str(numerator // denominator)

        if (numerator < 0) ^ (denominator < 0):
            m = "-"
        else:
            m = ""

        numerator = abs(numerator)
        denominator = abs(denominator)

        t = numerator // denominator

        rest = ""
        d = False
        ist1 = ""
        ist2 = ""

        seen = {}
        rem = numerator % denominator
        i = 0

        while rem != 0:
            if rem in seen:
                b = seen[rem]
                ist1 = rest[:b]
                ist2 = rest[b:]
                d = True
                break
            seen[rem] = i
            rem *= 10
            rest += str(rem // denominator)
            rem %= denominator
            i += 1

        if d:
            return m + str(t) + "." + ist1 + "(" + ist2 + ")"
        else:
            return m + str(t) + "." + rest

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-169"></a>

### 169. Majority Element

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/majority-element/)

**My approach:** Sort and take the middle value

**How I solved it:** I sort nums and return nums\[n//2\]. A value occurring more than n/2 times occupies a block longer than half the sorted array, so that block must cover the middle position.

**Time & space:** O(n log n) time and O(n) worst-case Python sort workspace.

**Implementation note:** The input array is modified, and the majority-exists guarantee is essential.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-12 03:06:42</summary>

`01_Accepted_20250312-030642.py`

```python
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        return nums[n//2]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-175"></a>

### 175. Combine Two Tables

**Easy** · SQL · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/combine-two-tables/)

**My approach:** Left join people with their addresses

**How I solved it:** I select firstName and lastName from Person and city and state from Address, matching personId. LEFT JOIN retains each person even when no address row matches; the address columns then become NULL.

**Time & space:** Cost depends on indexes and the SQL execution plan: a hash join can be O(P+A+R), while a nested loop can be O(P\*A+R), R=result rows.

**Implementation note:** This is SQL, so a single universal time/space bound would be misleading.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · SQL · 2026-08-27 22:33:49</summary>

`01_Accepted_20260827-223349.sql`

```sql
# Write your MySQL query statement below
SELECT
    p.firstName,
    p.lastName,
    a.city,
    a.state
FROM Person p
LEFT JOIN Address a ON p.personId = a.personId;
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-183"></a>

### 183. Customers Who Never Order

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/customers-who-never-order/)

**My approach:** Find customer IDs absent from orders

**How I solved it:** I collect order customer IDs into a list, scan customer IDs, and save those absent from that list. For each saved ID I filter the customer DataFrame to get its name and append it to a new Customers column. Absence from all orders is exactly the required condition.

**Time & space:** O(C\*O + C²) conservative time from list membership, repeated filtering, and row appends; O(C+O) working storage.

**Implementation note:** A vectorized anti-join or isin filter would avoid the repeated scans; this note describes the submitted loop version.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-31 17:31:56</summary>

`01_Accepted_20260831-173156.py`

```python
import pandas as pd

def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    l=[]
    s=[]
    for i in orders["customerId"]:
        l.append(i)
    for j in customers["id"]:
        if j in l:
            continue
        s.append(j)
    df = pd.DataFrame(columns=["Customers"])
    for i in s:
        t=customers[customers["id"] == i]["name"].iloc[0]
        df.loc[len(df)] = [t]
    return df
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-190"></a>

### 190. Reverse Bits

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-bits/)

**My approach:** Reverse a padded 32-bit string

**How I solved it:** I convert n to binary text, remove the prefix, and pad it to 32 characters. I reverse that string and parse it as base two. Padding is necessary because leading zero bits become trailing bits after reversal.

**Time & space:** O(1) time and space for fixed 32-bit input; O(w) for a generalized w-bit string.

**Implementation note:** Without zfill(32), the reversal would use the magnitude's shorter textual width.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-13 09:26:13</summary>

`01_Accepted_20250413-092613.py`

```python
class Solution:
    def reverseBits(self, n: int) -> int:
        bs = bin(n)[2:]
        bs = bs.zfill(32)
        reversed_binary_str = bs[::-1]
        result = int(reversed_binary_str, 2)
        return result

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-191"></a>

### 191. Number of 1 Bits

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/number-of-1-bits/)

**My approach:** Build binary text and count ones

**How I solved it:** I repeatedly take n modulo 2 and prepend that bit, dividing n by 2 each time. I then count '1' characters. Every remainder is one binary digit, so the final count is the population count.

**Time & space:** For b bits, O(b²) conservative string-building time and O(b) space; fixed-width problem inputs bound b.

**Implementation note:** The n==0 branch returns the string '0', not integer 0. It is outside a positive-only input contract but matters if the function is reused for zero.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-13 10:21:27</summary>

`01_Accepted_20250413-102127.py`

```python
class Solution:
    def hammingWeight(self, n: int) -> int:
            m=0
            if n == 0:
                return "0"
            binary = ""
            while n > 0:
                binary = str(n % 2) + binary
                n = n // 2
            for i in binary:
                if i=="1":
                    m+=1
            return m


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-195"></a>

### 195. Tenth Line

**Easy** · Shell · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/tenth-line/)

**My approach:** Print the tenth input record

**How I solved it:** awk increments NR for every input line. When NR reaches 10, I print that line and exit immediately. If the file contains fewer than ten lines, the condition is never reached and nothing is printed.

**Time & space:** Reads at most ten lines: O(B) time for their total bytes, with line-buffer storage.

**Implementation note:** The command expects an input file named file.txt in its working directory.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Shell · 2026-08-29 15:03:03</summary>

`01_Accepted_20260829-150303.sh`

```bash
# Read from the file file.txt and output the tenth line to stdout.
awk 'NR==10{print; exit}' file.txt
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-202"></a>

### 202. Happy Number

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/happy-number/)

**My approach:** Repeated digit-square sums

**How I solved it:** Both versions replace the number with the sum of squared decimal digits. The first recurses until a one-digit result is 1 or 7 (happy) or another digit (unhappy). The second tracks transformed values in a set; reaching 1 succeeds, and repeating a value detects a cycle that can never escape to 1.

**Time & space:** O(sum of digits processed over iterations) time. First: recursive-frame/digit-list storage; second: O(t) seen states for t transformations.

**Implementation note:** The first version relies on the base-10 fact that 1 and 7 are the only happy positive single digits.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-16 14:05:28</summary>

`01_Accepted_20250316-140528.py`

```python
class Solution:
    def sqsum(self,n):
        s=[i*i for i in n]
        st=sum(s)
        if st==1 or st==7:
            return True
        elif st<10:
            return False
        else:
            return self.sqsum([int(char) for char in str(st)])

    def isHappy(self, n: int) -> bool:
        digits = [int(char) for char in str(n)]
        return self.sqsum(digits)

```

</details>

<details>
<summary>Version 02 · Python · 2025-04-13 10:31:55</summary>

`02_Accepted_20250413-103155.py`

```python
class Solution:
    def isHappy(self, n: int) -> bool:  
        seen = set()
        while n != 1:
            s = 0
            while n > 0:
                s += (n % 10) ** 2
                n //= 10
            n = s
            if n in seen:
                return False
            seen.add(n)
        return True

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-203"></a>

### 203. Remove Linked List Elements

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/remove-linked-list-elements/)

**My approach:** Filter copied values and rebuild

**How I solved it:** I traverse the list into an array, keep only values unequal to val, and construct a fresh linked list. Filtering preserves the order of every retained value and removes all matching occurrences.

**Time & space:** O(n) time and O(n) working/output space.

**Implementation note:** The original nodes are not unlinked; the returned nodes are newly allocated.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-26 08:10:56</summary>

`01_Accepted_20250826-081056.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def listToLinkedList(self, arr: list) -> Optional[ListNode]:
        if not arr: 
            return None
        
        head = ListNode(arr[0]) 
        current = head
        for value in arr[1:]:  
            current.next = ListNode(value)
            current = current.next  
        return head
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        result = []
        current = head
        while current:             
            result.append(current.val)
            current = current.next 
        result = [x for x in result if x != val]
        return listToLinkedList(self,result)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-204"></a>

### 204. Count Primes

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-primes/)

**My approach:** Sieve of Eratosthenes

**How I solved it:** I mark every number below n as provisionally prime except 0 and 1. For each still-prime p up to the square root, I mark multiples starting at p\*p composite; smaller multiples already have a smaller prime factor. Summing the remaining true entries counts the primes.

**Time & space:** O(n log log n) time and O(n) space.

**Implementation note:** The array covers 0 through n-1, matching the strictly-less-than-n requirement.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-19 09:33:45</summary>

`01_Accepted_20250919-093345.py`

```python
class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0
        isPrime = [True] * n
        isPrime[0] = isPrime[1] = False
        p = 2
        while p * p < n:
            if isPrime[p]:
                for multiple in range(p * p, n, p):
                    isPrime[multiple] = False
            p += 1
        return sum(isPrime)

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-205"></a>

### 205. Isomorphic Strings

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/isomorphic-strings/)

**My approach:** Two-way character mapping

**How I solved it:** I build mappings from s characters to t characters and from t characters back to s. At every position an existing mapping must agree with the new pair. Checking both directions prevents two source characters from mapping to the same destination character.

**Time & space:** O(n) expected time and O(k) space, k=distinct mapped characters.

**Implementation note:** The initial length check rejects strings that cannot be aligned position by position.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-13 10:45:37</summary>

`01_Accepted_20250413-104537.py`

```python
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        mapping_s_to_t = {}
        mapping_t_to_s = {}
        for char_s, char_t in zip(s, t):
            if char_s in mapping_s_to_t:
                if mapping_s_to_t[char_s] != char_t:
                    return False
            else:
                mapping_s_to_t[char_s] = char_t
            if char_t in mapping_t_to_s:
                if mapping_t_to_s[char_t] != char_s:
                    return False
            else:
                mapping_t_to_s[char_t] = char_s        
        return True

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-206"></a>

### 206. Reverse Linked List

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-linked-list/)

**My approach:** Reverse copied list values

**How I solved it:** I collect the linked-list values in an array, reverse that array, and build a new linked list. The copied values now occur in the opposite traversal order, which is the required output sequence.

**Time & space:** O(n) time and O(n) working/output space.

**Implementation note:** This does not reverse the original next pointers in place.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-26 08:13:57</summary>

`01_Accepted_20250826-081357.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def listToLinkedList(self, arr: list) -> Optional[ListNode]:
        if not arr:
            return None
        
        head = ListNode(arr[0]) 
        current = head
        for value in arr[1:]:  
            current.next = ListNode(value) 
            current = current.next   
        return head
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        result = []
        current = head
        while current:               # traverse node by node
            result.append(current.val)
            current = current.next  
        result.reverse()
        return listToLinkedList(self,result)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-215"></a>

### 215. Kth Largest Element in an Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/kth-largest-element-in-an-array/)

**My approach:** Count the value range and walk downward

**How I solved it:** I allocate frequency bins from the minimum to maximum input value, using an offset for negative numbers. Walking bins from largest to smallest, I subtract each frequency from k. The first bin where k becomes nonpositive contains the kth largest value, including duplicates.

**Time & space:** O(n+R) time and O(R) space, R=max(nums)-min(nums)+1.

**Implementation note:** This performs well for a small value range but uses memory proportional to that range, not just array length.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-16 22:15:44</summary>

`01_Accepted_20260116-221544.py`

```python
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        mn = min(nums)
        mx = max(nums)
        offset = -mn
        freq = [0] * (mx - mn + 1)
        for num in nums:
            freq[num + offset] += 1
        for i in range(len(freq) - 1, -1, -1):
            k -= freq[i]
            if k <= 0:
                return i - offset
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-217"></a>

### 217. Contains Duplicate

**Easy** · Python · 3 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/contains-duplicate/)

**My approach:** Sort-neighbor and set-size versions

**How I solved it:** The first version sorts nums and checks adjacent values for equality; sorted duplicates must be neighbors. The later two versions construct a set and compare its size with the original list. A smaller set proves at least one value appeared more than once.

**Time & space:** First: O(n log n) time and O(n) worst-case sort workspace. Later: O(n) expected time and O(n) space.

**Implementation note:** Only the sorting version changes the input order.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-26 18:46:20</summary>

`01_Accepted_20250326-184620.py`

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                return True
        return False

```

</details>

<details>
<summary>Version 02 · Python · 2025-04-13 10:47:38</summary>

`02_Accepted_20250413-104738.py`

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        s=set(nums)
        if(len(s)==len(nums)):
            return False
        else:
            return True
```

</details>

<details>
<summary>Version 03 · Python · 2025-08-07 22:14:30</summary>

`03_Accepted_20250807-221430.py`

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        a=set(nums)
        if(len(nums)==len(a)):
            return False
        return True

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-226"></a>

### 226. Invert Binary Tree

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/invert-binary-tree/)

**My approach:** Recursively swap children

**How I solved it:** At every node I exchange left and right children, then invert each resulting subtree. Swapping every local pair mirrors the entire tree. A null subtree needs no work.

**Time & space:** O(n) time and O(h) recursion space.

**Implementation note:** The tree is modified in place and the original root is returned.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-05 16:34:12</summary>

`01_Accepted_20260105-163412.py`

```python
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-227"></a>

### 227. Basic Calculator II

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/basic-calculator-ii/)

**My approach:** Tokenize, collapse multiplication/division, then add/subtract

**How I solved it:** I remove spaces and split the expression into numbers and operators. I first evaluate multiplication and division from left to right, replacing their operands with the result and deleting consumed entries. I then evaluate the remaining additions and subtractions in order. This enforces precedence and left associativity.

**Time & space:** O(n²) worst-case time from middle-list deletions and string assembly; O(n) space.

**Implementation note:** Division uses int(a/b), which truncates toward zero through a floating-point intermediate.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-20 16:49:06</summary>

`01_Accepted_20260820-164906.py`

```python
class Solution:
    def calculate(self, s: str) -> int:
        s=s.strip()
        t=list(s)
        b=[]
        q=""
        for i in t:
            if i!=" ":
                q+=i
        a=[]
        num=""
        for i in q:
            if i.isdigit():
                num+=i
            else:
                a.append(int(num))
                b.append(i)
                num=""
        a.append(int(num))
        
        i=0
        while i<len(b):
            if b[i]=="*" or b[i]=="/":
                if b[i]=="*":
                    a[i]=a[i]*a[i+1]
                else:
                    a[i]=int(a[i]/a[i+1])
                a.pop(i+1)
                b.pop(i)
            else:
                i+=1
        
        ans=a[0]
        for i in range(len(b)):
            if b[i]=="+":
                ans+=a[i+1]
            else:
                ans-=a[i+1]
        
        return ans
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-228"></a>

### 228. Summary Ranges

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/summary-ranges/)

**My approach:** Track consecutive runs

**How I solved it:** I remember the start of the current range. Whenever nums\[i\] is not one more than its predecessor, the previous run ends, so I emit either one number or start-\>end and begin a new run. After scanning I flush the final run.

**Time & space:** O(n) time and O(1) working space plus O(n) output for bounded integers.

**Implementation note:** The code assumes sorted distinct input as specified by the problem.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-13 11:04:10</summary>

`01_Accepted_20250413-110410.py`

```python
class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        if not nums: 
            return []
        result = []
        start = nums[0]
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1] + 1:
                if start == nums[i - 1]:
                    result.append(str(start))
                else:
                    result.append(f"{start}->{nums[i - 1]}")
                start = nums[i]
        if start == nums[-1]:
            result.append(str(start))
        else:
            result.append(f"{start}->{nums[-1]}")
        return result

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-231"></a>

### 231. Power of Two

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/power-of-two/)

**My approach:** Repeated division by two

**How I solved it:** I repeatedly divide an even value by two and accept if it reaches 1. Encountering an odd value other than 1 rejects it, since a power of two has no odd factor. The first version uses floating-point division; the second uses integer division and an explicit final False.

**Time & space:** O(log(abs(n)+1)) iterations and O(1) space for bounded integers.

**Implementation note:** Integer division is the clearer choice for an integer-only predicate; n=0 is explicitly rejected.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-26 18:57:28</summary>

`01_Accepted_20250326-185728.py`

```python
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        a=0
        if(n==0):
            return False
        while(a==0):
            if(n==1):
                return True
            elif(n%2==0):
                n=n/2
            elif(n%2==1):
                return False
```

</details>

<details>
<summary>Version 02 · Python · 2025-04-13 11:13:24</summary>

`02_Accepted_20250413-111324.py`

```python
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        m=0
        if(n==0):
            return False
        if(n!=1):
            if(n%2==1):
                return False
        else:
            return True
        while(n>0):
            if(n%2==0):
                n=n//2
            elif(n==1):
                return True
            else:
                return False
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-234"></a>

### 234. Palindrome Linked List

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/palindrome-linked-list/)

**My approach:** Compare copied node values with their reversal

**How I solved it:** I collect all node values, copy and reverse the array, then compare it with the original array. Equality checks every symmetric value pair, so it exactly captures a palindromic traversal sequence.

**Time & space:** O(n) time and O(n) space.

**Implementation note:** Submission 02 adds an unrelated atexit hook that writes '0' to display\_runtime.txt. It does not improve runtime and is flagged while preserving the original file.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-11 17:26:36</summary>

`01_Accepted_20250911-172636.py`

```python
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        a=[]
        b=head
        while(b!=None):
            a.append(b.val)
            b=b.next
        fp=a[:]
        fp.reverse()
        if(a==fp):
            return True
        else:
            return False
```

</details>

<details>
<summary>Version 02 · Python · 2025-09-11 17:27:16</summary>

`02_Accepted_20250911-172716.py`

```python
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        __import__("atexit").register(lambda: open("display_runtime.txt",'w').write('0'))
        a=[]
        b=head
        while(b!=None):
            a.append(b.val)
            b=b.next
        fp=a[:]
        fp.reverse()
        if(a==fp):
            return True
        else:
            return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-237"></a>

### 237. Delete Node in a Linked List

**Medium** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/delete-node-in-a-linked-list/)

**My approach:** Copy the successor and bypass it

**How I solved it:** Because the given node is not the tail, I copy its successor's value into it and point its next link to the successor's successor. The visible sequence loses the original value at the supplied position, without needing access to the predecessor. Both submissions are algorithmically identical.

**Time & space:** O(1) time and O(1) auxiliary space.

**Implementation note:** This preserves the supplied node object but removes its successor from the reachable chain.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-11 09:03:41</summary>

`01_Accepted_20250911-090341.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def deleteNode(self, node: ListNode) -> None:
        node.val = node.next.val
        node.next = node.next.next
        """
        :type node: ListNode
        :rtype: void Do not return anything, modify node in-place instead.
        """
        
```

</details>

<details>
<summary>Version 02 · Python · 2025-09-11 09:04:04</summary>

`02_Accepted_20250911-090404.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def deleteNode(self, node: ListNode) -> None:
        node.val = node.next.val
        node.next = node.next.next
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-242"></a>

### 242. Valid Anagram

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/valid-anagram/)

**My approach:** Compare sorted letters or frequency maps

**How I solved it:** The first version sorts both character lists and compares them. The second rejects unequal lengths, counts each string's characters in a dictionary, and compares the dictionaries. Equal character multiplicities are exactly what defines anagrams.

**Time & space:** First: O(m log m+n log n) time, O(m+n) space. Second: O(m+n) expected time, O(k) space for distinct characters.

**Implementation note:** Under a fixed lowercase alphabet, the frequency-map storage is bounded.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-26 19:00:33</summary>

`01_Accepted_20250326-190033.py`

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a=list(s)
        b=list(t)
        a.sort()
        b.sort()
        if(a==b):
            return True
        else:
            return False
```

</details>

<details>
<summary>Version 02 · Python · 2025-04-13 11:18:28</summary>

`02_Accepted_20250413-111828.py`

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s = {}
        count_t = {}
        for char in s:
            count_s[char] = count_s.get(char, 0) + 1
        for char in t:
            count_t[char] = count_t.get(char, 0) + 1
        return count_s == count_t

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-258"></a>

### 258. Add Digits

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/add-digits/)

**My approach:** Repeat decimal digit sums

**How I solved it:** I consume digits using modulo and integer division while adding them to s. When the current number is exhausted, I return s if it is one digit; otherwise I restart with num=s and clear the accumulator. This directly simulates the required repeated digit sum.

**Time & space:** O(d) digit operations overall under unit-cost arithmetic, d=initial digit count; O(1) scalar storage.

**Implementation note:** This is iterative simulation rather than the constant-time digital-root formula.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-26 20:36:07</summary>

`01_Accepted_20250326-203607.py`

```python
class Solution:
    def addDigits(self, num: int) -> int:
        s=0
        while(True):
            s+=num%10
            num=num//10
            if(num==0):
                if(s%10==s):
                    return s
                else:
                    num=s
                    s=0


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-260"></a>

### 260. Single Number III

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/single-number-iii/)

**My approach:** Find values with frequency one

**How I solved it:** I visit every array entry and count its occurrences with nums.count. Values appearing exactly once are appended to the answer. The input guarantee makes the output contain exactly the two singleton values.

**Time & space:** O(n²) time and O(1) auxiliary space excluding the fixed two-element answer.

**Implementation note:** This does not implement the intended linear-time XOR partition method.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-07 19:03:19</summary>

`01_Accepted_20250307-190319.py`

```python
class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        j=0
        k=[]
        for i in nums:
            count = nums.count(i)
            if count==1:
                k.append(i)
        return k

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-268"></a>

### 268. Missing Number

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/missing-number/)

**My approach:** Sort and find the first index mismatch

**How I solved it:** I sort the numbers and compare each candidate i with nums\[i\]. Before the missing value, sorted entries equal their indices; the first mismatch identifies the gap. If the scan finds no gap, I return the largest present value plus one. Both submissions are identical.

**Time & space:** O(n log n) time and O(n) worst-case Python sort workspace.

**Implementation note:** The code assumes the guaranteed nonempty array and mutates its order.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-26 21:12:41</summary>

`01_Accepted_20250326-211241.py`

```python
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        for i in range(nums[-1]):
            if((i)!=nums[i]):
                return i
        return nums[-1]+1

```

</details>

<details>
<summary>Version 02 · Python · 2025-08-07 23:48:01</summary>

`02_Accepted_20250807-234801.py`

```python
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        for i in range(nums[-1]):
            if((i)!=nums[i]):
                return i
        return nums[-1]+1

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-278"></a>

### 278. First Bad Version

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/first-bad-version/)

**My approach:** Binary search the first true predicate

**How I solved it:** I maintain an interval containing the first bad version. A bad midpoint can be the first bad version, so I keep it as right. A good midpoint and everything before it are eliminated by setting left=mid+1. When the bounds meet, that version is the boundary.

**Time & space:** O(log n) calls to isBadVersion and O(1) space.

**Implementation note:** The API's good-then-bad monotonicity is what makes binary search valid.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-20 19:21:12</summary>

`01_Accepted_20250820-192112.py`

```python
class Solution(object):
    def firstBadVersion(self, n):
        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-283"></a>

### 283. Move Zeroes

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/move-zeroes/)

**My approach:** Compact nonzero values, then fill zeroes

**How I solved it:** I scan left to right and write each nonzero value to the next available front position. Because writes never move ahead of unread entries, this safely preserves nonzero order. I fill the remaining suffix with zeroes.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The operation changes nums in place and is stable for nonzero elements.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-05-11 09:16:47</summary>

`01_Accepted_20250511-091647.py`

```python
from typing import List
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        non_zero_index = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[non_zero_index] = nums[i]
                non_zero_index += 1
        for i in range(non_zero_index, len(nums)):
            nums[i] = 0

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-290"></a>

### 290. Word Pattern

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/word-pattern/)

**My approach:** Enforce a bijection between symbols and words

**How I solved it:** I split the sentence into words and require one word per pattern character. I maintain both character-to-word and word-to-character maps. Every new pair must agree with mappings already seen; using both directions prevents many-to-one matches.

**Time & space:** O(S) expected time and O(S) space including split words, S=sentence length plus pattern length.

**Implementation note:** For example, different pattern characters cannot both map to the same word.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-26 23:55:03</summary>

`01_Accepted_20250326-235503.py`

```python
class Solution:
    def wordPattern(self, p: str, s: str) -> bool:
        words = s.split()
        if len(p) != len(words):
            return False
        c = {}
        w = {}
        for char, word in zip(p, words):
            if char in c:
                if c[char] != word:
                    return False
            else:
                c[char] = word
            if word in w:
                if w[word] != char:
                    return False
            else:
                w[word] = char
        return True

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-326"></a>

### 326. Power of Three

**Easy** · C · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/power-of-three/)

**My approach:** Divide away factors of three

**How I solved it:** I repeatedly divide n by three when it is divisible. A positive value is a power of three exactly when this process ends at 1 without encountering another factor. The Python version rejects nonpositive values first; the C version ends by testing n==1.

**Time & space:** O(log n) iterations and O(1) space for positive bounded n.

**Implementation note:** The Python submission uses / and thus floats; // would preserve integer arithmetic.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-27 00:30:54</summary>

`01_Accepted_20250327-003054.py`

```python
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n<=0:
            return False
        while(n>0):
            if(n==1):
                return True
            elif(n%3==0):
                n=n/3
            else:
                return False
```

</details>

<details>
<summary>Version 02 · C · 2025-08-13 19:10:15</summary>

`02_Accepted_20250813-191015.c`

```c
bool isPowerOfThree(int n) {
    while(n>=3)
    {
        if(n%3==0){
            n=n/3;
        }
        else{
            return false;
        }
    }
    if(n==1){
        return true;
    }
    return false;
}
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-342"></a>

### 342. Power of Four

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/power-of-four/)

**My approach:** Divide away factors of four

**How I solved it:** I reject nonpositive values, repeatedly divide by four while divisible, and accept only when the remaining value is 1. This checks that every factor removed is a full factor of four.

**Time & space:** O(log n) iterations and O(1) space for bounded positive n.

**Implementation note:** The submitted /= uses floating point; integer division would make the intent clearer.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-27 00:41:31</summary>

`01_Accepted_20250327-004131.py`

```python
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if(n<=0):
            return False
        while(True):
            if(n%4==0):
                n/=4
            elif(n==1):
                return True
            else:
                return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-344"></a>

### 344. Reverse String

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-string/)

**My approach:** Swap mirrored character positions

**How I solved it:** I loop over the first half of the array and exchange s\[i\] with s\[len(s)-1-i\], using one temporary variable. Each symmetric pair is swapped once, while a middle character in an odd-length array stays in place.

**Time & space:** O(n) time and O(1) auxiliary space.

**Implementation note:** The input character array is reversed in place.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-27 00:45:55</summary>

`01_Accepted_20250327-004555.py`

```python
class Solution:
    def reverseString(self, s: List[str]) -> None:
        a=""
        for i in range(len(s)//2):
            a=s[i]
            s[i]=s[len(s)-1-i]
            s[len(s)-1-i]=a
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-345"></a>

### 345. Reverse Vowels of a String

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-vowels-of-a-string/)

**My approach:** Collect vowel indices, then swap them

**How I solved it:** I convert the string to a character list and record all vowel positions, considering both cases. I swap characters at the first and last recorded positions, then the next pair inward, and join the list. Consonant positions never move.

**Time & space:** O(n) time and O(n) space.

**Implementation note:** The separate list m of vowel characters is collected but not used in the swaps.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-27 19:14:25</summary>

`01_Accepted_20250327-191425.py`

```python
class Solution:
    def reverseVowels(self, t: str) -> str:
        n=[]
        m=[]
        a=""
        s=list(t)
        for i in range(len(s)):
            if(s[i] in "AEIOUaeiou"):
                m.append(s[i])
                n.append(i)
        for i in range(len(n)//2):
            a=s[n[i]]
            s[n[i]]=s[n[len(n)-i-1]]
            s[n[len(n)-i-1]]=a
        result = ''.join(s)
        return result
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-347"></a>

### 347. Top K Frequent Elements

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/top-k-frequent-elements/)

**My approach:** Count frequencies and sort the counts

**How I solved it:** I build a frequency dictionary, turn it into (count,value) pairs, sort ascending, reverse, and return the values from the first k pairs. Ordering by frequency places the most frequent distinct elements first.

**Time & space:** O(n+u log u) expected time and O(u) space, u=distinct values.

**Implementation note:** The set t duplicates dictionary membership tracking; this is a sorting-based approach rather than bucket selection.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-28 14:18:39</summary>

`01_Accepted_20260828-141839.py`

```python
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d=dict()
        t=set()
        l=[]
        for i in nums:
            if i not in t:
                d[i]=1
                t.add(i)
            else:
                d[i]+=1
        for i in d:
            l.append((d[i],i))
        l.sort()
        l=l[-1::-1]
        j=[]
        for i in range(k):
            j.append(l[i][1])
        return j
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-349"></a>

### 349. Intersection of Two Arrays

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/intersection-of-two-arrays/)

**My approach:** Intersect distinct-value sets

**How I solved it:** I convert both arrays to sets, then append each value from the first set that also belongs to the second. Sets eliminate duplicates, and membership checks select exactly the shared values.

**Time & space:** O(m+n) expected time and O(m+n) space.

**Implementation note:** Output order follows set iteration and is not guaranteed to be sorted.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-27 19:18:08</summary>

`01_Accepted_20250327-191808.py`

```python
class Solution:
    def intersection(self, n1: List[int], n2: List[int]) -> List[int]:
        a=set(n1)
        b=set(n2)
        l=[]
        for i in a:
            if i in b:
                l.append(i)
        return l
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-367"></a>

### 367. Valid Perfect Square

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/valid-perfect-square/)

**My approach:** Binary search for an exact square root

**How I solved it:** I search possible roots and compare mid\*mid with n. Smaller squares move the search right, larger squares move it left, and equality succeeds. Exhausting the search means no integer square root exists.

**Time & space:** O(log n) time and O(1) auxiliary space for bounded integers.

**Implementation note:** n=1 is handled separately because the initial upper boundary is n-1.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-20 19:34:22</summary>

`01_Accepted_20250820-193422.py`

```python
class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        if n==1:
            return True
        l,h=0,n-1
        while(l<=h):
            mid=(l+h)//2
            if(mid*mid==n):
                return True
            elif(mid*mid<n):
                l=mid+1
            elif(mid*mid>n):
                h=mid-1
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-371"></a>

### 371. Sum of Two Integers

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sum-of-two-integers/)

**My approach:** Delegate addition to sum

**How I solved it:** If b is zero I return a. Otherwise I place both values in a two-element list and call Python's sum. This produces their arithmetic sum but does not implement addition using bit operations.

**Time & space:** O(1) time and space for the problem's bounded integers.

**Implementation note:** This is a built-in shortcut, not a carry/XOR solution; it bypasses the intended no-addition exercise.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-16 23:46:28</summary>

`01_Accepted_20260116-234628.py`

```python
class Solution:
    def getSum(self, a: int, b: int) -> int:
        if(b==0):
            return a
        else:
            m=[a,b]
            return sum(m)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-372"></a>

### 372. Super Pow

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/super-pow/)

**My approach:** Reconstruct the exponent and call modular pow

**How I solved it:** I accumulate decimal exponent digits, multiplying by 10 after each one. This leaves one extra factor of 10, removed by x//10. I pass a, that exponent, and modulus 1337 to Python's three-argument pow, which computes a modular power without constructing the full a-to-the-exponent value.

**Time & space:** O(d) accumulation iterations plus O(log E) modular-power steps, E=exponent; arbitrary-precision digit accumulation adds cost and O(d) storage.

**Implementation note:** The submission constructs the whole exponent as a Python integer rather than processing exponent digits modulo a recurrence.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-09-01 15:30:08</summary>

`01_Accepted_20260901-153008.py`

```python
class Solution:
    def superPow(self, a: int, b: List[int]) -> int:
        mod = 1337
        x = 0
        for v in b:
            x += v
            x *= 10
        return pow(a, x//10, mod)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-374"></a>

### 374. Guess Number Higher or Lower

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/guess-number-higher-or-lower/)

**My approach:** Binary search with a final endpoint fallback

**How I solved it:** I query guess(mid) and discard the half inconsistent with its higher/lower response. A zero response returns the midpoint. The search range is 0..n-1, so if no match is found I return n as the remaining valid possibility.

**Time & space:** O(log n) API calls and O(1) space.

**Implementation note:** Starting at 1 and searching through n would match the API domain more directly; the current code may query 0 and repeats some midpoint API calls.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-19 19:08:30</summary>

`01_Accepted_20250819-190830.py`

```python
# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        l,r=0,n-1
        pick=1
        while(l<=r):
            mid=(l+r)//2
            if(guess(mid)==0):
                return mid
            elif(guess(mid)==1):
                l=mid+1
            else:
                r=mid-1
        return n


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-382"></a>

### 382. Linked List Random Node

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/linked-list-random-node/)

**My approach:** Choose a uniform index and walk to it

**How I solved it:** Each getRandom call first counts the list length, chooses a uniformly random integer index from 0 to length-1, and walks to that node. Each node owns exactly one index, so uniform index selection gives uniform node selection.

**Time & space:** Constructor: O(1). Each getRandom: O(n) time and O(1) auxiliary space.

**Implementation note:** The submission expects the random module to be available in the execution environment.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-11 00:40:13</summary>

`01_Accepted_20260311-004013.py`

```python
class Solution:
    def length(self, head):
        s = 0
        while head:
            s += 1
            head = head.next
        return s
    def __init__(self, head: Optional[ListNode]):
        self.head = head
    def getRandom(self) -> int:
        ln = self.length(self.head)
        r = random.randint(0, ln-1)
        temp = self.head
        k = 0
        while k != r:
            temp = temp.next
            k += 1
        return temp.val
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-383"></a>

### 383. Ransom Note

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/ransom-note/)

**My approach:** Consume matching magazine characters

**How I solved it:** I convert both strings to character lists. For each needed character I search the magazine list and remove one occurrence; if none remains I fail. Removal ensures a magazine character cannot be reused more times than supplied.

**Time & space:** O(r\*m) worst-case time and O(r+m) space, r=ransom length and m=magazine length.

**Implementation note:** List membership and removal are linear scans; a frequency table would avoid this repeated work.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-27 19:37:28</summary>

`01_Accepted_20250327-193728.py`

```python
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        r = list(ransomNote)
        m = list(magazine)
        for char in r:
            if char in m:
                m.remove(char)
            else:
                return False
        return True
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-387"></a>

### 387. First Unique Character in a String

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/first-unique-character-in-a-string/)

**My approach:** Count first, then find the earliest singleton

**How I solved it:** I count all characters in a dictionary. I scan the original string again and return the first position with count one; if none exists I return -1. The second pass preserves original order rather than dictionary order.

**Time & space:** O(n) expected time and O(k) space for k distinct characters.

**Implementation note:** For lowercase English letters, k is at most 26.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-27 19:48:05</summary>

`01_Accepted_20250327-194805.py`

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        char_count = {}
        for char in s:
            char_count[char] = char_count.get(char, 0) + 1
        for i, char in enumerate(s):
            if char_count[char] == 1:
                return i
        return -1

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-389"></a>

### 389. Find the Difference

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-difference/)

**My approach:** Sort both strings and find their first mismatch

**How I solved it:** I sort both character sequences and compare aligned positions. Before the inserted character, the sequences match; the first mismatch in the longer sequence identifies the extra character. If every compared position matches, the extra character is the last one.

**Time & space:** O(n log n) time and O(n) space.

**Implementation note:** Sorting retains duplicate multiplicities, which is necessary when the added character already existed.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-27 19:59:52</summary>

`01_Accepted_20250327-195952.py`

```python
class Solution:
    def findTheDifference(self, st: str, tt: str) -> str:
        s = sorted(st)
        t = sorted(tt)
        for i in range(len(s)):
            if s[i] != t[i]:
                return t[i]
        return t[-1]

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-392"></a>

### 392. Is Subsequence

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/is-subsequence/)

**My approach:** Search forward for each required character

**How I solved it:** For each character of s, I scan t beginning after the previous match. I append found characters to u and finally compare u with s. Advancing the start index after a match enforces subsequence order.

**Time & space:** O(len(s)\*len(t)) worst-case time because a failed search can rescan the same suffix; O(len(s)) space.

**Implementation note:** Returning False immediately after a failed search would avoid repeated scans of a suffix that has no match.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-07-02 21:23:44</summary>

`01_Accepted_20250702-212344.py`

```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        u=""
        v=0
        for i in range(len(s)):
            for j in range(v,len(t)):
                if(t[j]==s[i]):
                    u+=t[j]
                    v=j+1
                    break
        if u==s:
            return True
        else:
            return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-396"></a>

### 396. Rotate Function

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/rotate-function/)

**My approach:** Update rotation scores algebraically

**How I solved it:** I compute the initial weighted sum and the total array sum. Moving the last element to the front increases every other weight by one, so the new score is old score + total - n\*moved\_value. I apply this recurrence for every rotation and retain the maximum.

**Time & space:** O(n) time and O(1) auxiliary space.

**Implementation note:** No rotated arrays are constructed.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-09 23:17:15</summary>

`01_Accepted_20260109-231715.py`

```python
class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        f = sum(i * nums[i] for i in range(n))
        ma = f
        for i in range(1, n):
            f = f + total - n * nums[-i]
            ma = max(ma, f)

        return ma

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-412"></a>

### 412. Fizz Buzz

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/fizz-buzz/)

**My approach:** Test divisibility for each number

**How I solved it:** For each integer from 1 through n, I check divisibility by 3 and then 5 to produce FizzBuzz, Fizz, or Buzz. Numbers divisible by neither are converted to strings. The nested check ensures multiples of both receive the combined label.

**Time & space:** O(n) iterations, with number-formatting/output bytes additional; O(n) output entries.

**Implementation note:** The output stays in numerical order because the scan is sequential.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-26 20:51:47</summary>

`01_Accepted_20250426-205147.py`

```python
class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        l=[]
        for i in range(1,n+1):
            if(i%3==0):
                if(i%5==0):
                    l.append("FizzBuzz")
                else:
                    l.append("Fizz")
            elif(i%5==0):
                l.append("Buzz")
            else:
                l.append(str(i))
        return l
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-414"></a>

### 414. Third Maximum Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/third-maximum-number/)

**My approach:** Remove the two greatest distinct values

**How I solved it:** I deduplicate using a set. If at least three distinct values exist, I find and remove the maximum twice, then return the maximum remaining value. Otherwise I return the overall maximum. A fixed number of full scans avoids sorting.

**Time & space:** O(n) expected time and O(u) space, u=distinct values.

**Implementation note:** The sentinel is below the problem's allowed values; it is not a general unbounded-integer minimum.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-26 21:03:58</summary>

`01_Accepted_20250426-210358.py`

```python
class Solution:
    def thirdMax(self, n: List[int]) -> int:
        s=set(n)
        nums=list(s)
        if len(nums)>2:
            for _ in range(2):
                max_index = 0
                for j in range(len(nums)):
                    if nums[j] > nums[max_index]:
                        max_index = j
                nums.pop(max_index)
            z=-9223372036854775807

            for i in nums:
                if i>z:
                    z=i
            return z
        else:
            z=-9223372036854775807
            for i in nums:
                if i>z:
                    z=i
            return z


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-415"></a>

### 415. Add Strings

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/add-strings/)

**My approach:** Parse whole integers, then add

**How I solved it:** I manually accumulate each decimal string into a Python integer with value\*10+digit, add the two integers, and convert the sum back to text. I also change Python's integer-string conversion limit before processing.

**Time & space:** O(m+n) digit iterations plus big-integer parsing/formatting costs; O(m+n) digit storage.

**Implementation note:** This still converts complete strings to integers, contrary to the intended restriction. sys is not imported in the file, and the conversion-limit setting is a process-wide side effect.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-26 21:12:56</summary>

`01_Accepted_20250426-211256.py`

```python
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        sys.set_int_max_str_digits(10000)
        n1=0
        n2=0
        for i in num1:
            if(i=="1"):
                n1=n1*10+1
            if(i=="2"):
                n1=n1*10+2
            if(i=="3"):
                n1=n1*10+3
            if(i=="4"):
                n1=n1*10+4
            if(i=="5"):
                n1=n1*10+5
            if(i=="6"):
                n1=n1*10+6
            if(i=="7"):
                n1=n1*10+7
            if(i=="8"):
                n1=n1*10+8
            if(i=="9"):
                n1=n1*10+9
            if(i=="0"):
                n1=n1*10+0
        for i in num2:
            if(i=="1"):
                n2=n2*10+1
            if(i=="2"):
                n2=n2*10+2
            if(i=="3"):
                n2=n2*10+3
            if(i=="4"):
                n2=n2*10+4
            if(i=="5"):
                n2=n2*10+5
            if(i=="6"):
                n2=n2*10+6
            if(i=="7"):
                n2=n2*10+7
            if(i=="8"):
                n2=n2*10+8
            if(i=="9"):
                n2=n2*10+9
            if(i=="0"):
                n2=n2*10+0
        return(str(n1+n2))
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-442"></a>

### 442. Find All Duplicates in an Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-all-duplicates-in-an-array/)

**My approach:** Frequency array and a count-two scan

**How I solved it:** I allocate bins through max(nums), increment the bin for each value, and scan bins for frequency exactly two. Each qualifying index is appended once, so duplicate values appear once in the result.

**Time & space:** O(n+M) time and O(M) space, M=max(nums); M\<=n under the problem constraints.

**Implementation note:** This uses extra frequency storage rather than the requested constant-extra-space method.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-10 17:12:53</summary>

`01_Accepted_20260810-171253.py`

```python
class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        l=[0]*(max(nums)+1)
        t=[]
        for i in nums:
            l[i]+=1
        for i in range(len(l)):
            if(l[i]==2):
                t.append(i)
        return t
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-445"></a>

### 445. Add Two Numbers II

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/add-two-numbers-ii/)

**My approach:** Stacks plus carry for forward-order digits

**How I solved it:** I push each list's digits into a stack, letting me pop the least significant digits first. I add popped digits and carry, then prepend the resulting digit node to the output. Prepending reverses the construction order back to most-significant-first.

**Time & space:** O(m+n) time and O(m+n) stack/output space.

**Implementation note:** The loop continues while either stack or the carry remains.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-10 00:16:32</summary>

`01_Accepted_20251010-001632.py`

```python
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s1, s2 = [], []
        while l1:
            s1.append(l1.val)
            l1 = l1.next
        while l2:
            s2.append(l2.val)
            l2 = l2.next
        carry = 0
        head = None
        while s1 or s2 or carry:
            val1 = s1.pop() if s1 else 0
            val2 = s2.pop() if s2 else 0
            total_sum = val1 + val2 + carry
            digit = total_sum % 10 
            carry = total_sum // 10
            new_node = ListNode(digit)
            new_node.next = head
            head = new_node
        return head
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-448"></a>

### 448. Find All Numbers Disappeared in an Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/)

**My approach:** Set membership over the required range

**How I solved it:** I build a set of present values and scan every integer from 1 through len(nums). Values absent from the set are the missing numbers, appended in ascending order.

**Time & space:** O(n) expected time and O(n) auxiliary space plus output.

**Implementation note:** This does not meet the no-extra-space follow-up.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-04-26 21:22:58</summary>

`01_Accepted_20250426-212258.py`

```python

class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        s = set(nums)
        m = []
        for i in range(1,len(nums)+1):
            if i not in s:
                m.append(i)
        return m
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-451"></a>

### 451. Sort Characters By Frequency

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sort-characters-by-frequency/)

**My approach:** Sort character-frequency pairs

**How I solved it:** I count characters, sort (frequency,character) tuples in descending order, and append each character repeated by its count. This groups equal characters and places larger groups first. Equal-frequency groups follow the tuple tie-break, which is allowed.

**Time & space:** O(n+u log u) counting/sorting work; repeated concatenation can add O(n\*u) copying. O(n+u) space.

**Implementation note:** The extra seen set is redundant with dictionary membership.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-25 00:11:46</summary>

`01_Accepted_20260825-001146.py`

```python
class Solution:
    def frequencySort(self, s: str) -> str:
        a=dict()
        t=set()
        for i in s:
            if i not in t:
                t.add(i)
                a[i]=1
            else:
                a[i]+=1
        l=[]
        for i in a:
            l.append((a[i],i))
        l.sort()
        l=l[-1::-1]
        s=""
        for i in l:
            s+=i[1]*i[0]
        
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-470"></a>

### 470. Implement Rand10() Using Rand7()

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/implement-rand10-using-rand7/)

**My approach:** Rejection sampling from 49 equally likely outcomes

**How I solved it:** Two independent rand7 calls form x=(first-1)\*7+second, uniform on 1..49. I reject 41..49 and map 1..40 to 1..10 using modulo. Each result then has exactly four equally likely preimages, avoiding modulo bias.

**Time & space:** Expected O(1) time and O(1) space; no finite worst-case number of retries. Expected rand7 calls: 2\*49/40.

**Implementation note:** Rejecting the final nine outcomes is essential for equal probabilities.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-19 15:27:01</summary>

`01_Accepted_20260119-152701.py`

```python
# The rand7() API is already defined for you.
# def rand7():
# @return a random integer in the range 1 to 7

class Solution:
    def rand10(self):
        while(True):
            x = (rand7() - 1) * 7 + rand7()
            if x <= 40:
                return (x - 1) % 10 + 1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-478"></a>

### 478. Generate Random Point in a Circle

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/generate-random-point-in-a-circle/)

**My approach:** Polar coordinates with area-weighted radius

**How I solved it:** I choose an angle and use R\*sqrt(U) for the radius, then convert with cosine and sine and add the center. The square root makes the probability inside radius r proportional to r², matching disk area.

**Time & space:** O(1) time and O(1) space per point.

**Implementation note:** The code uses 3.1415 instead of math.pi, leaving a small angular gap and making the theoretical distribution slightly nonuniform. A clean version should use math.tau or 2\*math.pi.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-18 00:00:40</summary>

`01_Accepted_20260118-000040.py`

```python
import random
import math
class Solution:
    def __init__(self, radius: float, x_center: float, y_center: float):
        self.R = radius
        self.cx = x_center
        self.cy = y_center
    def randPoint(self) -> List[float]:
        t = random.uniform(0,2*3.1415)
        r = self.R*(random.random()**0.5)
        x = self.cx+r*math.cos(t)
        y = self.cy+r*math.sin(t)
        return [x, y]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-492"></a>

### 492. Construct the Rectangle

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/construct-the-rectangle/)

**My approach:** Enumerate factor pairs and pick the closest

**How I solved it:** The first submission scans divisors through area/2, stores pairs with length\>=width, and chooses the smallest difference. The later version checks only through sqrt(area), adds both factors, sorts them, and returns the central pair. Complementary factors closest to the square root minimize the difference.

**Time & space:** First: O(A+d²) time due to repeated min(b), O(d) space. Later: O(sqrt(A)+d log d) time, O(d) space; d counts stored factors.

**Implementation note:** A perfect square adds its square-root factor twice, giving the correct equal middle pair.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-21 21:22:00</summary>

`01_Accepted_20260121-212200.py`

```python
class Solution:
    def constructRectangle(self, area: int) -> List[int]:
        a=[]
        b=[]
        c={}
        if area==1:
            return [1,1]
        for i in range(1,area//2+1):
            if (area%i==0):
                if(i>=area//i):
                    a.append([i,area//i])
                else:
                    a.append([area//i,i])
        for i in range(len(a)):
            b.append(a[i][0]-a[i][1])
            c[str(i)]=b[i]
        a_list = [key for key, value in c.items() if value == min(b)]
        return a[int(a_list[0])]

```

</details>

<details>
<summary>Version 02 · Python · 2026-01-21 21:22:47</summary>

`02_Accepted_20260121-212247.py`

```python
class Solution:
    def constructRectangle(self, area: int) -> List[int]:
        l = []
        for i in range(1,int(area**0.5) + 1):
            if area % i == 0:
                l.append(i)
                l.append(int(area//i))
        l.sort()
        return[l[len(l)//2], l[len(l)//2-1]]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-500"></a>

### 500. Keyboard Row

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/keyboard-row/)

**My approach:** Test whether a word adds any new row letters

**How I solved it:** I lowercase each word and concatenate it with each keyboard-row string. If the union set has the same size as that row, every word letter already belongs to the row. I retain the original spelling for matching words.

**Time & space:** O(T) time, T=total input characters; O(L) temporary space for the longest word plus output.

**Implementation note:** The three keyboard rows have fixed size, so checking all three is constant-factor work.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-19 11:11:11</summary>

`01_Accepted_20250919-111111.py`

```python
class Solution:
    def findWords(self, words: List[str]) -> List[str]:
        l1="qwertyuiop"
        l2="asdfghjkl"
        l3="zxcvbnm"
        res=[]
        for word in words:
            w=word.lower()
            if len(set(l1+w))==len(l1) or len(set(l2+w))==len(l2) or len(set(l3+w))==len(l3) :
                res.append(word)
        return res


                
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-504"></a>

### 504. Base 7

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/base-7/)

**My approach:** Repeated division by seven

**How I solved it:** I save the sign, use the absolute value, and repeatedly prepend num modulo 7 while dividing by 7. Remainders appear least-significant-first, so prepending produces the correct representation. Zero has its own return case.

**Time & space:** For d base-7 digits, O(d²) conservative string-building time and O(d) space.

**Implementation note:** The leading minus sign is restored after converting the magnitude.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-19 09:45:39</summary>

`01_Accepted_20250919-094539.py`

```python
class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        sign = "-" if num < 0 else ""
        num = abs(num)
        result = ""
        while num:
            result = str(num % 7) + result
            num //= 7
        return sign + result
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-509"></a>

### 509. Fibonacci Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/fibonacci-number/)

**My approach:** Keep only the previous two Fibonacci values

**How I solved it:** I handle n=0 and n=1 directly. For later indices, a and b represent consecutive Fibonacci values; simultaneous assignment replaces them with b and a+b. After reaching n, b is the answer.

**Time & space:** O(n) time and O(1) auxiliary space for bounded integers.

**Implementation note:** This avoids both recursive recomputation and an entire DP array.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-21 20:57:33</summary>

`01_Accepted_20260121-205733.py`

```python
class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        a, b = 0, 1
        for i in range(2, n + 1):
            a, b = b, a + b
        return b
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-540"></a>

### 540. Single Element in a Sorted Array

**Medium** · Python · 3 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/single-element-in-a-sorted-array/)

**My approach:** Binary search using duplicate-pair parity

**How I solved it:** Before the singleton, duplicate pairs start at even indices; after it, that alignment shifts. The first version uses neighbor comparisons and midpoint parity to select a side. The later versions force mid even, compare mid with mid+1, and discard a matching pair or keep the left side containing the break.

**Time & space:** O(log n) time and O(1) space for all three submissions.

**Implementation note:** Submissions 02 and 03 have the same algorithm; 02 explicitly imports List.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-10 20:56:23</summary>

`01_Accepted_20251010-205623.py`

```python
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        l, h = 0, n - 1
        while True:
            mid = (h + l) // 2
            if mid == 0 or mid == n - 1:
                return nums[mid]
            if nums[mid] == nums[mid - 1]:
                if mid % 2 == 0:
                    h = mid - 2
                else:
                    l = mid + 1
            elif nums[mid] == nums[mid + 1]:
                if mid % 2 == 0:
                    l = mid + 2
                else:
                    h = mid - 1
            else:
                return nums[mid]

```

</details>

<details>
<summary>Version 02 · Python · 2025-10-10 20:58:04</summary>

`02_Accepted_20251010-205804.py`

```python
from typing import List

class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l, h = 0, len(nums) - 1
        while l < h:
            mid = (l + h) // 2
            if mid % 2 == 1:
                mid -= 1
            if nums[mid] == nums[mid + 1]:
                l = mid + 2
            else:
                h = mid
        return nums[l]

```

</details>

<details>
<summary>Version 03 · Python · 2025-10-10 20:58:15</summary>

`03_Accepted_20251010-205815.py`

```python
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l, h = 0, len(nums) - 1
        while l < h:
            mid = (l + h) // 2
            if mid % 2 == 1:
                mid -= 1
            if nums[mid] == nums[mid + 1]:
                l = mid + 2
            else:
                h = mid
        return nums[l]

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-557"></a>

### 557. Reverse Words in a String III

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-words-in-a-string-iii/)

**My approach:** Reverse letters within each word

**How I solved it:** I split the sentence, reverse each word with slicing, append a space after it, then remove the final extra space. Word order remains unchanged while each word's character order reverses.

**Time & space:** O(n²) conservative time from growing-string concatenation; O(n) space.

**Implementation note:** The problem's single-space format makes splitting and rejoining appropriate.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-10 21:57:57</summary>

`01_Accepted_20260110-215757.py`

```python
class Solution:
    def reverseWords(self, s: str) -> str:
        t=s.split()
        w=""
        for i in t:
            w+=i[::-1]+" "
        return w[:len(w)-1:]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-575"></a>

### 575. Distribute Candies

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/distribute-candies/)

**My approach:** Minimum of variety and allowance

**How I solved it:** I count distinct candy types with a set. The sister can eat n/2 candies, so she cannot obtain more than n/2 types or more than the number of types available. Taking one of each type reaches the smaller of those two bounds.

**Time & space:** O(n) expected time and O(u) space for u distinct types.

**Implementation note:** This directly returns the achievable maximum without simulating distribution.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-19 11:16:43</summary>

`01_Accepted_20250919-111643.py`

```python
class Solution:
    def distributeCandies(self, candyType: List[int]) -> int:
        a=set(candyType)
        return min(len(candyType)//2,len(a))
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-593"></a>

### 593. Valid Square

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/valid-square/)

**My approach:** Compare all six squared distances

**How I solved it:** I calculate and sort the distances between every pair of points. A square has four equal positive side distances and two equal larger diagonal distances. These checks exclude repeated points and require the square's distance pattern without needing to order the vertices.

**Time & space:** O(1) time and O(1) space: there are always four points.

**Implementation note:** Squared distances avoid floating-point square roots.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-29 23:59:13</summary>

`01_Accepted_20260129-235913.py`

```python
class Solution:
    def validSquare(self, p1, p2, p3, p4):
        def dist(a, b):
            return (a[0] - b[0])**2 + (a[1] - b[1])**2
        d = [dist(p1, p2), dist(p1, p3),dist(p1, p4),dist(p2, p3),dist(p2, p4),dist(p3, p4)]
        d.sort()
        return (d[0] > 0 and d[0] == d[1] == d[2] == d[3] and d[4] == d[5] and d[3] < d[4])

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-628"></a>

### 628. Maximum Product of Three Numbers

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-product-of-three-numbers/)

**My approach:** Compare the only two extreme triple candidates

**How I solved it:** After sorting, I consider the three largest values and, when signs are mixed, the two smallest values times the largest. Two very negative values can make a large positive product. The better candidate is the maximum possible triple product.

**Time & space:** O(n log n) time and O(n) worst-case Python sort workspace.

**Implementation note:** The input is sorted in place; special branches handle all-positive, all-negative, and three-element cases.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-21 22:17:09</summary>

`01_Accepted_20260121-221709.py`

```python
class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        if(nums[0]>=0 or nums[-1]<0 or len(nums)==3):
            return nums[-1]*nums[-2]*nums[-3]
        else:
            if nums[-1]*nums[-2]*nums[-3] > nums[0]*nums[1]*nums[-1] :
                return nums[-1]*nums[-2]*nums[-3]
            else:
                return nums[0]*nums[1]*nums[-1]

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-641"></a>

### 641. Design Circular Deque

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/design-circular-deque/)

**My approach:** Fixed-capacity circular buffer

**How I solved it:** I store k slots, a front index, a rear index pointing to the next back insertion slot, and the current size. Insertions/deletions move an index modulo k and update size. Front/rear reads use those boundaries, while size distinguishes full and empty states even when indices coincide.

**Time & space:** Initialization O(k); each deque operation O(1); total storage O(k).

**Implementation note:** Deleting only moves indices; old slot contents are ignored outside the active range.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-10 00:25:17</summary>

`01_Accepted_20251010-002517.py`

```python
class MyCircularDeque:

    def __init__(self, k: int):
        self.k = k
        self.deque = [0] * k
        self.front = 0
        self.rear = 0
        self.size = 0
    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.front = (self.front - 1 + self.k) % self.k
        self.deque[self.front] = value
        self.size += 1
        return True
    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        self.deque[self.rear] = value
        self.rear = (self.rear + 1) % self.k
        self.size += 1
        return True
    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % self.k
        self.size -= 1
        return True
    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.rear = (self.rear - 1 + self.k) % self.k
        self.size -= 1
        return True
    def getFront(self) -> int:
        if self.isEmpty():
            return -1
        return self.deque[self.front]
    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        return self.deque[(self.rear - 1 + self.k) % self.k]
    def isEmpty(self) -> bool:
        return self.size == 0
    def isFull(self) -> bool:
        return self.size == self.k
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-680"></a>

### 680. Valid Palindrome II

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/valid-palindrome-ii/)

**My approach:** Two pointers with one deletion choice

**How I solved it:** I compare characters from both ends until they mismatch. At that first mismatch, a valid answer must delete either the left or the right character. I check both resulting substrings against their reversals and accept if either is a palindrome.

**Time & space:** O(n) time and O(n) temporary space from slices/reversals.

**Implementation note:** The code does not use constant space because it materializes candidate substrings.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-11 09:47:43</summary>

`01_Accepted_20260111-094743.py`

```python
class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                return s[l+1:r+1] == s[l+1:r+1][::-1] or s[l:r] == s[l:r][::-1]
        return True
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-692"></a>

### 692. Top K Frequent Words

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/top-k-frequent-words/)

**My approach:** Count in a list, then sort by frequency and word

**How I solved it:** I keep a set of seen words and a list of \[frequency,word\] records. Repeated words scan that record list to increment their count. I sort records by negative count and then alphabetically, and return the first k words.

**Time & space:** O(n\*u\*L + u log u\*L) conservative time, u=distinct words and L=max word length; O(u) records plus output.

**Implementation note:** The linear lookup for each repeated word is the bottleneck; the set does not eliminate that scan.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-19 23:48:32</summary>

`01_Accepted_20260819-234832.py`

```python
class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        l=[]
        t=set()
        for i in words:
            if i not in t:
                t.add(i)
                l.append([1,i])
            else:
                for j in l:
                    if j[1]==i:
                        j[0]+=1
        l.sort(key=lambda x:(-x[0],x[1]))
        t=[]
        for i in range(k):
            t.append(l[i][1])
        return t
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-704"></a>

### 704. Binary Search

**Easy** · C · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/binary-search/)

**My approach:** Halve a sorted search interval

**How I solved it:** I compare target with the midpoint value. Equality returns its index; a larger midpoint eliminates the right half, and a smaller midpoint eliminates the left half. If the interval becomes empty, I return -1.

**Time & space:** O(log n) time and O(1) space.

**Implementation note:** The input must be sorted in increasing order.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · C · 2025-08-06 15:56:28</summary>

`01_Accepted_20250806-155628.c`

```c
int search(int* a, int numsSize, int target) {
    int l=0,r=numsSize-1;
    while(l<=r)
    {
        int mid = (l+r)/2;
        if(a[mid]==target){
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
    return -1;
}
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-728"></a>

### 728. Self Dividing Numbers

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/self-dividing-numbers/)

**My approach:** Check every digit of every candidate

**How I solved it:** For each number in the inclusive interval, I extract its decimal digits. A zero digit rejects the number, and every other digit must divide the original number evenly. Only candidates passing all digit checks are appended.

**Time & space:** O((right-left+1)\*d) time and O(1) working space plus output, d=max digit count.

**Implementation note:** I test divisibility against the original n, while t is consumed for digit extraction.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-21 22:28:42</summary>

`01_Accepted_20260121-222842.py`

```python
class Solution:
    def isit(self, n):
        t = n
        while t > 0:
            d = t % 10
            if d == 0 or n % d != 0:
                return False
            t //= 10
        return True
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        ans = []
        for i in range(left, right + 1):
            if self.isit(i):
                ans.append(i)
        return ans

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-744"></a>

### 744. Find Smallest Letter Greater Than Target

**Easy** · C · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-smallest-letter-greater-than-target/)

**My approach:** Upper-bound binary search with wraparound

**How I solved it:** I binary-search the first letter strictly greater than target. Letters equal to target move the lower bound right too. The final insertion index is the answer, and index modulo the array length wraps to the first letter if no larger letter exists.

**Time & space:** O(log n) time and O(1) space.

**Implementation note:** Using strict greater-than, rather than greater-or-equal, matches the requirement.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · C · 2025-08-06 16:14:45</summary>

`01_Accepted_20250806-161445.c`

```c
char nextGreatestLetter(char* a, int b, char target) {
    int l=0,r=b-1;
    while(l<=r)
    {
        int mid = (l+r)/2;
        if(a[mid]>target)
        {
            r=mid-1;
        }
        else{
            l=mid+1;
        }
    }
    return a[l % b];
}
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-747"></a>

### 747. Largest Number At Least Twice of Others

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/largest-number-at-least-twice-of-others/)

**My approach:** Compare the maximum against every other value

**How I solved it:** I find the maximum, count entries no greater than half of it, and record the position of its first occurrence. With the guaranteed unique maximum, exactly n-1 qualifying entries means the largest is at least twice every other number.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The maximum itself is included in the counting loop but does not qualify when positive; the problem's unique-maximum constraints make the final count work.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-02-27 12:04:14</summary>

`01_Accepted_20260227-120414.py`

```python
class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        a=max(nums)
        s=0
        pos=0
        b=False
        for i in nums:
            if (i != a and b==False):
                pos+=1
            if(i==a):
                b=True
            if a>=2*i:
                s+=1
        if(s==len(nums)-1):
            return pos
        else:
            return -1

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-786"></a>

### 786. K-th Smallest Prime Fraction

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/k-th-smallest-prime-fraction/)

**My approach:** Enumerate and sort numeric fraction values

**How I solved it:** I generate all ordered pairs of different array values and store each fraction as a float keyed by its pair's string. Sorting these numeric values puts proper fractions first. Since k is within the number of proper fractions, the kth entry gives the desired pair, which I parse back from its string.

**Time & space:** O(n² log n) time and O(n²) storage for bounded-size values.

**Implementation note:** The code includes unnecessary fractions above 1, uses floating comparison, repeatedly rebuilds key lists, and returns a tuple despite the List annotation.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-02-23 02:41:27</summary>

`01_Accepted_20260223-024127.py`

```python
class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
        a=dict()
        for i in arr:
            for j in arr:
                if(i!=j):
                    a[str([i,j])] = i/j
        so=dict(sorted(a.items(), key=lambda item: item[1]))
        for m in range(len(str(list(so)[k-1]))):
            if str(list(so)[k-1])[m]==" ":
                p1=m
            if str(list(so)[k-1])[m]=="]":
                p2=m

        num1=int(str(list(so)[k-1])[1:p1-1])
        num2=int(str(list(so)[k-1])[p1+1:p2])
        return num1,num2
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-804"></a>

### 804. Unique Morse Code Words

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/unique-morse-code-words/)

**My approach:** Encode words and count distinct encodings

**How I solved it:** For each lowercase letter I look up its Morse code and concatenate those codes into the word's transformation. I insert transformations into a set and return its size. Different words sharing an encoding contribute only once.

**Time & space:** O(sum L\_i²) conservative concatenation time and O(T) encoded storage, T=total encoded characters.

**Implementation note:** The 26-entry lookup assumes lowercase English letters.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-19 11:23:07</summary>

`01_Accepted_20250919-112307.py`

```python
class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        a=set()
        b=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]

        for i in words:
            l=""
            for j in i:
                l=l+b[ord(j)-97]
            if(l not in a):
                a.add(l)
        return len(a)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-824"></a>

### 824. Goat Latin

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/goat-latin/)

**My approach:** Apply the Goat Latin rule word by word

**How I solved it:** For a vowel-starting word I keep its letters; otherwise I move its first letter to the end. I append ma, then i+1 copies of a for the ith word, and join all transformed words with spaces.

**Time & space:** O(T+w²) time and output space, T=input characters and w=word count.

**Implementation note:** The increasing suffix lengths make output size itself quadratic in the number of words.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-15 01:44:11</summary>

`01_Accepted_20250315-014411.py`

```python
class Solution:
    def toGoatLatin(self, st: str) -> str:
        s = st.split(" ")
        result = []
        for i in range(len(s)):
            if s[i][0] in 'AEIOUaeiou':
                m = s[i] + "ma"
            else:
                m = s[i][1:] + s[i][0] + "ma"
            m += "a" * (i + 1)
            result.append(m)
        return(" ".join(result))
              
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-832"></a>

### 832. Flipping an Image

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/flipping-an-image/)

**My approach:** Reverse each row and invert every bit

**How I solved it:** I reverse every row in place to flip horizontally. I then replace each entry with 1-entry, exchanging zero and one. Applying these two operations to every row gives the requested flipped and inverted image.

**Time & space:** O(m\*n) time and O(1) auxiliary space.

**Implementation note:** The input image is modified and returned.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-10 22:45:47</summary>

`01_Accepted_20260110-224547.py`

```python
class Solution:
    def flipAndInvertImage(self, image: List[List[int]]) -> List[List[int]]:
        for row in image:
            row.reverse()
            for i in range(len(row)):
                row[i] = 1 - row[i]
        return image

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-844"></a>

### 844. Backspace String Compare

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/backspace-string-compare/)

**My approach:** Simulate typing with character stacks

**How I solved it:** For each string I push ordinary characters. A # pops the last character when one exists; on an empty stack it does nothing. Comparing the two final stacks compares the actual typed text.

**Time & space:** O(m+n) time and O(m+n) space.

**Implementation note:** The stack naturally handles several backspaces and backspaces at the beginning.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-10 22:57:21</summary>

`01_Accepted_20260110-225721.py`

```python
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(t):
            s = []
            for ch in t:
                if ch == "#":
                    if s:
                        s.pop()
                else:
                    s.append(ch)
            return s
        return build(s) == build(t)

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-852"></a>

### 852. Peak Index in a Mountain Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/peak-index-in-a-mountain-array/)

**My approach:** Binary search by the mountain slope

**How I solved it:** I test whether the midpoint exceeds both neighbors. If it is still rising toward mid+1, the peak lies to the right; otherwise I move left. The guaranteed mountain shape gives exactly one rising-to-falling transition.

**Time & space:** O(log n) time and O(1) space.

**Implementation note:** The implementation directly reads neighbors and relies on the valid-mountain constraints; a general array routine needs explicit boundary care.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-11 17:53:20</summary>

`01_Accepted_20251011-175320.py`

```python
class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        n=len(arr)
        h,l=n-1,0
        while(h>=l):
            mid=(h+l)//2
            if(arr[mid]>arr[mid+1] and arr[mid]>arr[mid-1]):
                return mid
            if(arr[mid]<arr[mid+1]):
                l=mid+1
            else:
                h=mid-1
        return l
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-875"></a>

### 875. Koko Eating Bananas

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/koko-eating-bananas/)

**My approach:** Binary search the smallest feasible eating speed

**How I solved it:** For a candidate speed I sum ceil(pile/speed), computing each ceiling using quotient and remainder. Too many hours means the speed is too small; a feasible speed lets me search lower. I return the final lower bound. If there is exactly one hour per pile, the maximum pile is necessary.

**Time & space:** O(n log n+n log M) time, M=max pile; O(n) worst-case sort workspace.

**Implementation note:** Sorting the piles is unnecessary for the feasibility check and changes the input.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-11 16:50:16</summary>

`01_Accepted_20260811-165016.py`

```python
class Solution:
    def minEatingSpeed(self, p: List[int], hi: int) -> int:
        def check(p, mid, hi):
            s = 0
            for i in p:
                if(i // mid != 0 and i % mid == 0):
                    s+=i//mid
                else:
                    s+=((i//mid)+1)
            if(s > hi):
                return 1
            if(s <= hi):
                return -1
        if(len(p) == hi):
            return max(p)
        p.sort()
        l = 1
        h = max(p)
        mid = 0
        while(l <= h):
            mid = (h + l) // 2
            t = check(p, mid, hi)
            if(t==-1):
                h=mid-1
            else:
                l=mid+1
        return l
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-876"></a>

### 876. Middle of the Linked List

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/middle-of-the-linked-list/)

**My approach:** Advance fast twice as quickly as slow

**How I solved it:** Both pointers begin at the head. Each iteration moves fast two links and slow one. When fast cannot take another two-step move, slow has traveled half the list and points to the middle, specifically the second middle for even length.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The returned node is from the original list, including its remaining suffix.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-11 09:11:52</summary>

`01_Accepted_20250911-091152.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        fast,slow=head,head
        while(fast!=None and fast.next!=None):
            fast,slow=fast.next.next,slow.next
        return slow
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-884"></a>

### 884. Uncommon Words from Two Sentences

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/uncommon-words-from-two-sentences/)

**My approach:** Set difference with repeated-word exclusions

**How I solved it:** I collect distinct words from each sentence and separately record words repeated within either sentence. The symmetric difference keeps words appearing in exactly one sentence; removing repeated words leaves those occurring exactly once overall.

**Time & space:** O(T) expected time and O(T) space, T=total sentence characters.

**Implementation note:** The output's ordering is arbitrary because it comes from a set.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 22:22:53</summary>

`01_Accepted_20260329-222253.py`

```python
class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        A=s1.split(" ")
        B=s2.split(" ")
        a=set()
        b=set()
        no=set()
        for i in A:
            if(i not in a):
                a.add(i)
            else:
                no.add(i)
        for i in B:
            if(i not in b):
                b.add(i)
            else:
                no.add(i)
        c=a.symmetric_difference(b)
        c=c.difference(no)
        return list(c)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-905"></a>

### 905. Sort Array By Parity

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/sort-array-by-parity/)

**My approach:** Stable even/odd partition

**How I solved it:** I collect even values and odd values into separate arrays and concatenate evens first. The first submission uses two comprehensions, while the second uses one scan with a branch. Both preserve relative order inside each parity group.

**Time & space:** O(n) time and O(n) auxiliary/output space.

**Implementation note:** This is a partition by parity, not a numeric sort.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-10 22:59:31</summary>

`01_Accepted_20260110-225931.py`

```python
class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        e=[i for i in nums if i%2==0]
        o=[i for i in nums if i%2==1]
        return e+o
```

</details>

<details>
<summary>Version 02 · Python · 2026-01-10 23:01:19</summary>

`02_Accepted_20260110-230119.py`

```python
class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        e,o=[],[]
        for i in nums:
            if i%2==0:
                e.append(i)
            else:
                o.append(i)
        return e+o
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-912"></a>

### 912. Sort an Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sort-an-array/)

**My approach:** Counting sort with a negative-value offset

**How I solved it:** I allocate a frequency array, count every input, then emit values in increasing bin order with their multiplicities. Nonnegative input uses bins starting at zero; input containing negatives uses an offset from min(nums). Ascending bins create a sorted output.

**Time & space:** O(n+R) time and O(n+R) space; R=max+1 for nonnegative input, otherwise max-min+1.

**Implementation note:** Memory depends on the represented numeric range.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-29 15:36:09</summary>

`01_Accepted_20260129-153609.py`

```python
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if min(nums) >= 0:
            a = [0] * (max(nums) + 1)
            for i in nums:
                a[i] += 1
            b = []
            for i in range(len(a)):
                d = a[i]
                while d != 0:
                    b.append(i)
                    d -= 1
            return b
        else:
            mn = min(nums)
            mx = max(nums)
            a = [0] * (mx - mn + 1)
            for x in nums:
                a[x - mn] += 1
            b = []
            for i in range(len(a)):
                d = a[i]
                while d != 0:
                    b.append(i + mn)
                    d -= 1
            return b

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-917"></a>

### 917. Reverse Only Letters

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-only-letters/)

**My approach:** Reverse letters using a stack

**How I solved it:** I collect alphabetic characters, then scan the original string again. At a letter position I pop the last collected letter; at a nonletter I copy the original character. Popping reverses only the letters while punctuation stays in its original position.

**Time & space:** O(n²) conservative string-concatenation time and O(n) space.

**Implementation note:** The letter test is Python isalpha; the problem uses a limited character set.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-11 09:33:43</summary>

`01_Accepted_20260111-093343.py`

```python
class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        l = []
        for c in s:
            if c.isalpha():
                l.append(c)
        res = ""
        for c in s:
            if c.isalpha():
                res += l.pop()
            else:
                res += c
        return res

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-922"></a>

### 922. Sort Array By Parity II

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sort-array-by-parity-ii/)

**My approach:** Separate parities and interleave them

**How I solved it:** I collect even and odd values separately, then append one even followed by one odd until all evens are used. The guaranteed equal counts make every even index receive an even value and every odd index an odd value.

**Time & space:** O(n) time and O(n) space.

**Implementation note:** The while(5) loop is effectively an infinite loop whose explicit break controls termination.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-11 09:17:29</summary>

`01_Accepted_20260111-091729.py`

```python
class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        a,e,o=[],[],[]
        for i in range(len(nums)):
            if(nums[i]%2==0):
                e.append(nums[i])
            else:
                o.append(nums[i])
        i=0
        while(5):
            if(i==len(e)):
                break
            a.append(e[i])
            a.append(o[i])
            i+=1
        return a
            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-961"></a>

### 961. N-Repeated Element in Size 2N Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/n-repeated-element-in-size-2n-array/)

**My approach:** Return the first repeated value

**How I solved it:** I keep previously seen values in a list. On each new input, I return it if it already occurs in that list; otherwise I append it. Only the N-repeated value can repeat under the input guarantee, so the first duplicate is the answer.

**Time & space:** O(n²) worst-case time and O(n) space.

**Implementation note:** Membership is in a list, not a set, and therefore is linear.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-19 11:28:32</summary>

`01_Accepted_20250919-112832.py`

```python
class Solution:
    def repeatedNTimes(self, nums: List[int]) -> int:
        list1 = []
        for i in nums :
            if i in list1 :
                return i
            else :
                list1.append(i)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-977"></a>

### 977. Squares of a Sorted Array

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/squares-of-a-sorted-array/)

**My approach:** Count absolute values or sort the squares

**How I solved it:** The first submission counts absolute values in bins and emits each magnitude squared in ascending order. The second simply builds all squares and sorts them. Both work because squaring preserves order among nonnegative magnitudes.

**Time & space:** First: O(n+M) time and O(n+M) space, M=max absolute value. Second: O(n log n) time and O(n) space.

**Implementation note:** Neither submission uses the linear two-pointer merge available from the sorted input.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-05 14:18:07</summary>

`01_Accepted_20260805-141807.py`

```python
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        t=[]
        for i in nums:
            t.append(abs(i))
        k=[0]*(max(t)+1)
        for i in t:
            k[i]+=1
        s=[]
        for i in range(len(k)):
            if(k[i]>0):
                while(k[i]!=0):
                    s.append(i**2)
                    k[i]-=1
        return s
        


```

</details>

<details>
<summary>Version 02 · Python · 2026-08-05 14:19:31</summary>

`02_Accepted_20260805-141931.py`

```python
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        s=[]
        for i in nums:
            s.append(i*i)
        s.sort()
        return s
        


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-989"></a>

### 989. Add to Array-Form of Integer

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/add-to-array-form-of-integer/)

**My approach:** Align reversed digits and propagate carries

**How I solved it:** I reverse num and the decimal digits of k so equal places align, padding num if necessary. I add k's digits into those positions, then propagate any values at least 10 into the next place. Finally I reverse the result back to normal digit order.

**Time & space:** O(n+d) time and O(n+d) space, d=digits in k.

**Implementation note:** A final carry appends a new leading digit after reversal; the working num is a reversed copy of the input.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-11 15:10:25</summary>

`01_Accepted_20260811-151025.py`

```python
class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        l = list(str(k))
        num = num[-1::-1]
        l = l[-1::-1]
        while len(num) < len(l):
            num.append(0)
        for i in range(len(l)):
            num[i] += int(l[i])
        for i in range(len(num)):
            if num[i] >= 10:
                if i < len(num) - 1:
                    num[i + 1] += num[i] // 10
                else:
                    num.append(num[i] // 10)
                num[i] %= 10
        return num[-1::-1]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1010"></a>

### 1010. Pairs of Songs With Total Durations Divisible by 60

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/)

**My approach:** Group songs by remainder

**How I solved it:** I group actual durations by their remainder modulo 60. Complementary groups r and (60-r)%60 form valid pairs. I process each pair of groups once; distinct groups contribute size1\*size2, while remainders 0 and 30 contribute choose(size,2).

**Time & space:** O(n) expected time and O(n) space because full durations are stored.

**Implementation note:** Keeping only 60 counts would reduce auxiliary storage to O(1).

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-28 21:35:12</summary>

`01_Accepted_20260828-213512.py`

```python
class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        d=dict()
        s=0
        for i in time:
            r=i%60
            if str(r) not in d:
                d[str(r)]=[i]
            else:
                d[str(r)].append(i)
        l=[]
        for i in d:
            x=(60-int(i))%60
            if str(x) in d and int(i)<=x:
                l.append((int(i),x))
        for i in l:
            t=i[0]
            tt=i[1]
            if t==tt:
                s+=len(d[str(t)])*(len(d[str(t)])-1)//2
            else:
                s+=len(d[str(t)])*len(d[str(tt)])
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1037"></a>

### 1037. Valid Boomerang

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/valid-boomerang/)

**My approach:** Nonzero cross product

**How I solved it:** I form two vectors from the first point and compare their cross-products. Equality means the determinant is zero and the points are collinear; inequality gives nonzero triangle area and therefore a boomerang.

**Time & space:** O(1) time and O(1) space.

**Implementation note:** Repeated points automatically yield a zero determinant and are rejected.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-14 23:06:17</summary>

`01_Accepted_20260114-230617.py`

```python
class Solution:
    def isBoomerang(self, points: List[List[int]]) -> bool:
        x1, y1 = points[0]
        x2, y2 = points[1]
        x3, y3 = points[2]
        return (x2 - x1)*(y3 - y1) != (x3 - x1)*(y2 - y1)

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1038"></a>

### 1038. Binary Search Tree to Greater Sum Tree

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/)

**My approach:** Reverse inorder with a running sum

**How I solved it:** I traverse right subtree, node, then left subtree. In a BST this visits values from largest to smallest. I add each original value to a running total and replace it with that total, which already contains every larger value.

**Time & space:** O(n) time and O(h) recursion space.

**Implementation note:** The tree is updated in place and its root is returned.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 22:59:27</summary>

`01_Accepted_20250803-225927.py`

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstToGst(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        self.total = 0
        
        def reverse_inorder(node):
            if not node:
                return
            reverse_inorder(node.right)
            self.total += node.val
            node.val = self.total
            reverse_inorder(node.left)
        
        reverse_inorder(root)
        return root
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1108"></a>

### 1108. Defanging an IP Address

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/defanging-an-ip-address/)

**My approach:** Replace dots while rebuilding text

**How I solved it:** I scan the address and append ordinary characters unchanged. For every dot I append \[.\]. This expands each separator into the required defanged spelling while retaining all digits.

**Time & space:** O(n²) conservative time for repeated string concatenation and O(n) space; valid IPv4 lengths are bounded.

**Implementation note:** The function constructs a new string rather than changing the immutable input.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-27 22:01:37</summary>

`01_Accepted_20260327-220137.py`

```python
class Solution:
    def defangIPaddr(self, add: str) -> str:
        s=""
        for i in add:
            if i!=".":
                s+=i
            else:
                s+="[.]"
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1128"></a>

### 1128. Number of Equivalent Domino Pairs

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/number-of-equivalent-domino-pairs/)

**My approach:** Canonicalize each domino and count pairs

**How I solved it:** I sort the two values in each domino into a tuple, making \[a,b\] and \[b,a\] share a key. I count equal keys and add c\*(c-1)/2 for each group, which is the number of unordered pairs in that group.

**Time & space:** O(n) expected time and O(u) space for distinct domino types.

**Implementation note:** Sorting two values takes constant time.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-28 21:06:36</summary>

`01_Accepted_20260828-210636.py`

```python
class Solution:
    def numEquivDominoPairs(self, d: List[List[int]]) -> int:
        q=dict()
        for i in d:
            i=tuple(sorted(i))
            if i not in q:
                q[i]=1
            else:
                q[i]+=1
        s=0
        for i in q:
            s+=q[i]*(q[i]-1)//2
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1189"></a>

### 1189. Maximum Number of Balloons

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-number-of-balloons/)

**My approach:** Consume the letters needed for balloon

**How I solved it:** I count b, a, l, o, and n. I repeatedly consume one b/a/n and two l/o while enough letters remain, incrementing the answer. This stops producing words when the limiting letter is exhausted.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The insufficient-letter branch contains bare exit, which does not break the loop. It wastes iterations and may depend on the environment defining exit; break would express the intended control flow.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-07 23:11:21</summary>

`01_Accepted_20260807-231121.py`

```python
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        b=0
        a=0
        l=0
        o=0
        n=0
        for i in text:
            if i=="b":
                b+=1
            if i=="a":
                a+=1
            if i=="l":
                l+=1
            if i=="o":
                o+=1
            if i=="n":
                n+=1
        c=0
        for i in range(b):
            if(b <1 or a<1 or n<1 or l<2 or o<2):
                exit
            else:
                b-=1
                a-=1
                n-=1
                l-=2
                o-=2
                c+=1
        return c
                
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1281"></a>

### 1281. Subtract the Product and Sum of Digits of an Integer

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/)

**My approach:** Accumulate digit product and sum

**How I solved it:** I convert n to text and visit each digit, adding it to s and multiplying it into p. Starting the product at 1 and sum at 0 gives their neutral values. I return p-s after every digit has contributed.

**Time & space:** O(d) digit work and O(d) string space, d=number of digits.

**Implementation note:** A zero digit correctly makes the product zero.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:53:23</summary>

`01_Accepted_20260122-185323.py`

```python
class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        s,p=0,1
        for i in str(n):
            s+=int(i)
            p*=int(i)
        return p-s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1282"></a>

### 1282. Group the People Given the Group Size They Belong To

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/group-the-people-given-the-group-size-they-belong-to/)

**My approach:** Fill one pending bucket per group size

**How I solved it:** I append each person's index to the bucket for their required size. When that bucket reaches exactly that size, I add it to the result and replace it with a new empty list. Every emitted group therefore has the size all its members requested.

**Time & space:** O(n) expected time and O(n) total bucket/output space.

**Implementation note:** defaultdict is assumed available but is not imported in this submission.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 23:05:34</summary>

`01_Accepted_20250803-230534.py`

```python
class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
        groups = defaultdict(list)
        result = []
        for person_id, size in enumerate(groupSizes):
            groups[size].append(person_id)
            if len(groups[size]) == size:
                result.append(groups[size])
                groups[size] = []
        return result
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1290"></a>

### 1290. Convert Binary Number in a Linked List to Integer

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/)

**My approach:** Sum binary positional values

**How I solved it:** I collect the linked-list bits in an array. Starting at exponent length-1, I add bit\*2^exponent and decrease the exponent at each step. This is the definition of a most-significant-bit-first binary number.

**Time & space:** O(n) iterations and O(n) array space for the bounded list length; arbitrary-size powers have additional bit costs.

**Implementation note:** A streaming accumulator value=value\*2+bit could avoid the intermediate array.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-11 17:32:51</summary>

`01_Accepted_20250911-173251.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next 101 3
class Solution:
    def getDecimalValue(self, head: Optional[ListNode]) -> int:
        a=head
        b=[]
        while(a!=None):
            b.append(a.val)
            a=a.next
        i=0
        k=len(b)-1
        for j in b:
            i=i+j*2**k
            k=k-1
        return i
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1295"></a>

### 1295. Find Numbers with Even Number of Digits

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/)

**My approach:** Count even-length decimal representations

**How I solved it:** For each positive number I compute len(str(number)) and increment the answer when that length is even. Decimal text has one character per digit for these positive inputs.

**Time & space:** O(sum d\_i) time and O(max d\_i) temporary space for digit lengths d\_i.

**Implementation note:** The positivity constraint avoids counting a minus sign as a digit.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-17 22:19:24</summary>

`01_Accepted_20260317-221924.py`

```python
class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        a=0
        for i in nums:
            if(len(str(i))%2==0):
                a+=1
        return a
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1302"></a>

### 1302. Deepest Leaves Sum

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/deepest-leaves-sum/)

**My approach:** Find maximum leaf depth, then collect its leaves

**How I solved it:** A breadth-first pass records the greatest depth of any leaf. A second depth-first pass collects leaf values at exactly that depth, and I sum them. Separating the passes makes the target depth explicit before summing.

**Time & space:** O(n) time and O(w+h+L) space for queue width w, recursion height h, and collected deepest leaves L.

**Implementation note:** The helper's name says lowest leaf, but it computes the maximum leaf depth. deque is expected from the environment.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-11 01:17:18</summary>

`01_Accepted_20260311-011718.py`

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def height_of_lowest_leaf(self,root):
        if not root:
            return 0
        max_height = 0
        queue = deque([(root, 0)])  # (node, height)
        while queue:
            node, height = queue.popleft()
            if not node.left and not node.right:
                max_height = max(max_height, height)
            if node.left:
                queue.append((node.left, height + 1))
            if node.right:
                queue.append((node.right, height + 1))
        return max_height
    def find_leaves_at_height(self,root, target_height):
        result = []
        def dfs(node, current_height):
            if node is None:
                return
            if node.left is None and node.right is None and current_height == target_height:
                result.append(node.val)
            dfs(node.left, current_height + 1)
            dfs(node.right, current_height + 1)

        dfs(root, 0)
        return result
    def deepestLeavesSum(self, root: Optional[TreeNode]) -> int:
        h=self.height_of_lowest_leaf(root)
        r=self.find_leaves_at_height(root,h)
        return sum(r)
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1304"></a>

### 1304. Find N Unique Integers Sum up to Zero

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/)

**My approach:** Use canceling positive/negative pairs

**How I solved it:** I append 1,-1, then 2,-2, and so on. Each pair sums to zero and uses fresh values. For odd n I include zero first and construct pairs for the remaining even count.

**Time & space:** O(n) time, O(1) working space, and O(n) output.

**Implementation note:** The special n=1 case returns \[0\].

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-09-01 15:34:00</summary>

`01_Accepted_20260901-153400.py`

```python
class Solution:
    def sumZero(self, n: int) -> List[int]:
        l=[]
        if(n==1):
            return [0]
        if(n%2==0):
            j=1
            for i in range(n//2):
                l.append(j)
                l.append(-1*j)
                j+=1
        else:
            l.append(0)
            n-=1
            j=1
            for i in range(n//2):
                l.append(j)
                l.append(-1*j)
                j+=1
        return l

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1323"></a>

### 1323. Maximum 69 Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-69-number/)

**My approach:** Change the first six to nine

**How I solved it:** I scan the decimal digits from left to right and change only the first 6 into 9. A change at an earlier position increases the number more than a change at any later position. If no 6 exists, I return the original value.

**Time & space:** O(d²) conservative concatenation time and O(d) space; d is bounded by the problem.

**Implementation note:** The flag a prevents a second change.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 20:32:54</summary>

`01_Accepted_20260122-203254.py`

```python
class Solution:
    def maximum69Number (self, num: int) -> int:
        s=""
        a=False
        if "6" in str(num):
            for i in str(num):
                if(i=="6" and a==False):
                    s+="9"
                    a=True
                    continue
                s+=i
        else:
            return num
        return int(s)

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1331"></a>

### 1331. Rank Transform of an Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/rank-transform-of-an-array/)

**My approach:** Sort distinct values and map them to ranks

**How I solved it:** I collect distinct input values, sort them, and assign ranks starting at 1. I then replace each original array value with its dictionary rank. Equal values share a rank, and smaller distinct values receive smaller ranks without gaps.

**Time & space:** O(n+u log u) expected time and O(u) extra space, u=distinct values.

**Implementation note:** The original array is overwritten with ranks.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-27 23:42:54</summary>

`01_Accepted_20260827-234254.py`

```python
class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        l=[]
        d=dict()
        t=set()
        for i in arr:
            if i not in t:
                l.append(i)
                t.add(i)
        l.sort()
        i=1
        for a in l:
            d[a]=i
            i+=1
        for i in range(len(arr)):
            arr[i]=d[arr[i]]
        return arr
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1342"></a>

### 1342. Number of Steps to Reduce a Number to Zero

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/)

**My approach:** Simulate the reduction rules

**How I solved it:** Until num becomes zero, I divide it by two if even and subtract one if odd, counting every operation. The loop directly follows the permitted rule at each state.

**Time & space:** O(log(num+1)) operations and O(1) auxiliary space for bounded integers.

**Implementation note:** An odd step is followed by a halving step, so the number of operations scales with bit length.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 20:16:22</summary>

`01_Accepted_20260122-201622.py`

```python
class Solution:
    def numberOfSteps(self, num: int) -> int:
        c=0
        while(num!=0):
            c+=1
            if num%2==0:
                num//=2
            else:
                num-=1
        return c
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1346"></a>

### 1346. Check If N and Its Double Exist

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-if-n-and-its-double-exist/)

**My approach:** Check complementary values among earlier entries

**How I solved it:** Before inserting x into a seen set, I check whether 2\*x has appeared or whether x is even and x/2 has appeared. This detects either ordering of a number and its double. Inserting afterward ensures two different positions are used.

**Time & space:** O(n) expected time and O(n) space.

**Implementation note:** A pair of zeroes is detected only on the second zero, as required.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-19 11:46:28</summary>

`01_Accepted_20250919-114628.py`

```python
class Solution:
    def checkIfExist(self, arr: List[int]) -> bool:
        seen = set()
        for x in arr:
            if 2*x in seen or (x % 2 == 0 and x // 2 in seen):
                return True
            seen.add(x)
        return False

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1351"></a>

### 1351. Count Negative Numbers in a Sorted Matrix

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/)

**My approach:** Per-row binary search after range checks

**How I solved it:** For each descending row I compute its maximum and minimum, immediately count an all-negative row, or skip an all-nonnegative row. Otherwise I binary-search the first negative index and count the suffix.

**Time & space:** O(m\*n) time overall because min/max scan every row; O(1) auxiliary space.

**Implementation note:** Despite the binary search, the full row scans prevent an O(m log n) bound.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-13 23:34:05</summary>

`01_Accepted_20250813-233405.py`

```python
class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        s = 0
        for row in grid:
            m = max(row)
            mn = min(row)
            # Case 1: All negative
            if m < 0:
                s += len(row)
                continue
            # Case 2: All non-negative
            if mn >= 0:
                continue
            
            # Binary search for first negative
            l, h = 0, len(row) - 1
            while l <= h:
                mid = (l + h) // 2
                if row[mid] < 0:
                    h = mid - 1
                else:
                    l = mid + 1
            s += len(row) - l  # l is first negative index
        return s

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1365"></a>

### 1365. How Many Numbers Are Smaller Than the Current Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/)

**My approach:** Count values and sum smaller bins

**How I solved it:** I build frequency bins through the maximum value. For each original value x, I slice bins below x and sum them. Every occurrence in those bins corresponds to an array number strictly smaller than x.

**Time & space:** O(n\*M+M) time and O(n+M) space, M=max(nums).

**Implementation note:** A single prefix-sum pass would avoid reslicing and summing for every value.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-28 22:06:10</summary>

`01_Accepted_20260128-220610.py`

```python
class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        a=[0]*(max(nums)+1)
        c=[]
        for i in nums:
            a[i]+=1
        for i in nums:
            b=a[0:i]
            c.append(sum(b))
        return c

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1390"></a>

### 1390. Four Divisors

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/four-divisors/)

**My approach:** Cache divisor-pair scans

**How I solved it:** For each distinct input value I test divisors through its square root and add both members of each factor pair, avoiding duplication for square roots. More than four divisors rejects early; exactly four gives their sum. A cache reuses that result for repeated inputs.

**Time & space:** O(n + sum sqrt(v)) time over distinct v, O(u) cache space and constant-sized temporary divisor lists.

**Implementation note:** Each occurrence of a qualifying number contributes its cached divisor sum.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-31 18:06:56</summary>

`01_Accepted_20260831-180656.py`

```python
class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        def dos(i):
            l = []
            j = 1
            while j * j <= i:
                if i % j == 0:
                    l.append(j)
                    if j != i // j:
                        l.append(i // j)
                    if len(l) > 4:
                        return -1
                j += 1
            if len(l) == 4:
                return sum(l)
            return -1
        d = {}
        for i in nums:
            if i not in d:
                d[i] = dos(i)
        s = 0
        for i in nums:
            if d[i] != -1:
                s += d[i]
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1408"></a>

### 1408. String Matching in an Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/string-matching-in-an-array/)

**My approach:** Count containment across all word pairs

**How I solved it:** For each word I test whether it is a substring of every word in the list. It always matches itself; more than one match therefore means it occurs in another word, so I include it.

**Time & space:** O(w²\*L²) conservative substring-search bound and O(w) output, w=word count and L=max length.

**Implementation note:** The distinct-word guarantee makes the self-match counting interpretation valid.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-05 16:41:35</summary>

`01_Accepted_20260805-164135.py`

```python
class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        l=[]
        c=0
        for i in words:
            c=0
            for j in words:
                if(i in j):
                    c+=1
            if(c>1):
                l.append(i)
        return l
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1464"></a>

### 1464. Maximum Product of Two Elements in an Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/)

**My approach:** Sort and select the two largest values

**How I solved it:** I sort nums and return (largest-1)\*(second\_largest-1). Since the allowed values are positive, increasing either chosen value cannot reduce the product after subtracting one.

**Time & space:** O(n log n) time and O(n) worst-case Python sort workspace.

**Implementation note:** The input order is changed; tracking two maxima would avoid sorting.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-30 17:00:39</summary>

`01_Accepted_20260330-170039.py`

```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        return (nums[-1]-1)*(nums[-2]-1)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1492"></a>

### 1492. The kth Factor of n

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/the-kth-factor-of-n/)

**My approach:** Enumerate divisors in increasing order

**How I solved it:** I test every integer from 1 through n and append those dividing n evenly. The loop already generates factors in sorted order. I return index k-1 if it exists, or -1 otherwise.

**Time & space:** O(n) time and O(d) space, d=number of divisors.

**Implementation note:** The implementation stores every factor even when only the kth is needed.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 21:45:21</summary>

`01_Accepted_20260309-214521.py`

```python
class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        a=[]
        for i in range(1,n+1):
            if(n%i==0):
                a.append(i)
        if (k<=len(a)):
            return a[k-1]
        return -1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1497"></a>

### 1497. Check If Array Pairs Are Divisible by k

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k/)

**My approach:** Match complementary remainder-group sizes

**How I solved it:** I group numbers by remainder modulo k. A remainder r needs k-r modulo k as a partner. Distinct complementary groups must have equal sizes; a group complementary to itself must have even size. A processed set prevents checking the same pair twice.

**Time & space:** O(n) expected time and O(n) space because complete numbers are stored in groups.

**Implementation note:** Python's nonnegative remainder for positive k also handles negative array values.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-28 23:02:59</summary>

`01_Accepted_20260828-230259.py`

```python
class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        d=dict()
        for i in arr:
            j=i%k
            if j not in d:
                d[j]=[i]
            else:
                d[j].append(i)
        t=set()
        for i in d:
            if i not in t:
                j=(k-i)%k
                if i==j:
                    if len(d[i])%2!=0:
                        return False
                else:
                    if j not in d or len(d[i])!=len(d[j]):
                        return False
                t.add(i)
                t.add(j)
        return True
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1502"></a>

### 1502. Can Make Arithmetic Progression From Sequence

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/)

**My approach:** Sort and compare consecutive differences

**How I solved it:** I sort the array, compute previous-minus-current for adjacent values, and put those differences in a set. Exactly one distinct difference means every gap is equal, which defines an arithmetic progression after rearrangement.

**Time & space:** O(n log n) time and O(n) space.

**Implementation note:** Negative gaps are fine because all are computed in the same direction; the problem guarantees at least two values.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-17 18:21:51</summary>

`01_Accepted_20260817-182151.py`

```python
class Solution:
    def canMakeArithmeticProgression(self, arr: List[int]) -> bool:
        arr.sort()
        l=[]
        a=0
        k=0
        for i in arr:
            if(a==0):
                a+=1
                continue
            l.append(arr[k]-i)
            k+=1
        t=set(l)
        if(len(t)==1):
            return True
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1523"></a>

### 1523. Count Odd Numbers in an Interval Range

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/)

**My approach:** Subtract prefix counts of odd values

**How I solved it:** The count of odd integers from 0 through high is (high+1)//2. The count strictly below low is low//2. Subtracting the second from the first gives the number of odds in the inclusive interval.

**Time & space:** O(1) time and O(1) space for bounded integers.

**Implementation note:** This handles both endpoint parities without separate branches.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-28 23:13:08</summary>

`01_Accepted_20260828-231308.py`

```python
class Solution:
    def countOdds(self, low: int, high: int) -> int:
        return (high+1)//2-low//2
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1539"></a>

### 1539. Kth Missing Positive Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/kth-missing-positive-number/)

**My approach:** List gaps, then extend beyond the maximum

**How I solved it:** I test every positive number below max(arr) for absence from the input and collect those gaps. If there are not enough, I append consecutive values above the maximum. The kth entry of this increasing missing-number list is the answer.

**Time & space:** O(M\*n+k) time and O(M+k) space, M=max(arr).

**Implementation note:** The condition grows the list slightly farther than necessary, but returning n\[k-1\] still selects the requested missing value.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-10 17:52:54</summary>

`01_Accepted_20251010-175254.py`

```python
class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        j=max(arr)
        n=[]
        for i in range(1,j):
            if(i not in arr):
                n.append(i)
        if(k>len(n)-1):
            m=1
            while(k!=len(n)-1):
                n.append(j+m)
                m=m+1
        return n[k-1]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1556"></a>

### 1556. Thousand Separator

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/thousand-separator/)

**My approach:** Build the formatted number from right to left

**How I solved it:** I scan the digits backward and prepend a dot before each new group after three processed digits. Prepending the digit then reconstructs the original order with right-aligned groups of three. Numbers below 1000 return directly.

**Time & space:** O(d²) conservative string-work time and O(d) space.

**Implementation note:** The submission prints intermediate strings; those debug prints are preserved in the original code.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-03 22:32:08</summary>

`01_Accepted_20260803-223208.py`

```python
class Solution:
    def thousandSeparator(self, n: int) -> str:
        if(n<1000):
            return str(n)
        s=str(n) # 123891383
                 # 012345678
        t=0
        k=""
        for i in range(len(s)-1,-1,-1):
            if(t%3==0 and t!=0):
                k="."+k
            k=s[i]+k
            t+=1
            print(k)
        return k

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1588"></a>

### 1588. Sum of All Odd Length Subarrays

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sum-of-all-odd-length-subarrays/)

**My approach:** Enumerate odd lengths and starting positions

**How I solved it:** For each odd length I slide every valid starting index, slice the corresponding subarray, and add its sum. This visits every odd-length subarray exactly once.

**Time & space:** O(n³) time because slicing and summing cost the subarray length; O(n) temporary space.

**Implementation note:** A contribution-counting approach would be faster, but it is not used here.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 19:06:21</summary>

`01_Accepted_20260309-190621.py`

```python
class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        s,o = 0,1
        while o <= len(arr):
            st = 0
            while st + o <= len(arr):
                s += sum(arr[st:st+o])
                st += 1
            o += 2      
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1598"></a>

### 1598. Crawler Log Folder

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/crawler-log-folder/)

**My approach:** Track directory depth

**How I solved it:** I increment depth for a child-directory log, leave it unchanged for ./, and decrement for ../ only when above the root. The final depth is exactly how many parent moves are needed to return to root.

**Time & space:** O(n) time and O(1) space for fixed-size log categories.

**Implementation note:** The final negative-depth check is redundant because the update rules never let depth go below zero.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-03 22:08:23</summary>

`01_Accepted_20260803-220823.py`

```python
class Solution:
    def minOperations(self, logs: List[str]) -> int:
        s=0
        for i in logs:
            if(i=="../" and s!=0):
                s-=1
            elif(i=="../" and s==0):
                continue
            elif(i=="./"):
                continue
            else:
                s+=1
        if(s<0):
            return 0
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1624"></a>

### 1624. Largest Substring Between Two Equal Characters

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/largest-substring-between-two-equal-characters/)

**My approach:** Use the first and last positions of each character

**How I solved it:** I store all indices for every character. For characters appearing more than once, I subtract first index from last index and then subtract one to exclude the endpoints. The widest matching endpoints maximize the enclosed substring for that character.

**Time & space:** O(n) expected time and O(n) space.

**Implementation note:** Only first/last positions are needed; the current code stores every occurrence.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-28 21:17:36</summary>

`01_Accepted_20260828-211736.py`

```python
class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        d=dict()
        t=set()
        j=0
        for i in s:
            if i not in t:
                d[i]=[j]
                t.add(i)
            else:
                d[i].append(j)
            j+=1
        l=[]
        for i in d:
            if(len(d[i])>1):
                l.append(i)
        if(len(l)==0):
            return -1
        else:
            m=-1
            for i in l:
                t=d[i][0]
                tt=d[i][-1]
                m=max(m,tt-t-1)
        return m

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1629"></a>

### 1629. Slowest Key

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/slowest-key/)

**My approach:** Compute durations and resolve ties lexicographically

**How I solved it:** The first key duration equals its release time; each later duration is the difference between consecutive release times. I find the maximum duration, collect all keys having it, and return the lexicographically largest key.

**Time & space:** O(n) time and O(n) space.

**Implementation note:** The code creates and trims an extra duration slot, which does not change the result.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-24 22:16:48</summary>

`01_Accepted_20260824-221648.py`

```python
class Solution:
    def slowestKey(self, r: List[int], ke: str) -> str:
        k=0
        a=False
        l=[0]*(len(r)+1)
        for i in range(len(r)):
            if a==False:
                a=True
                continue
            l[i]=r[i]-r[k]
            k+=1
        l[0]=r[0]
        l=l[0:len(r):1]
        a=max(l)
        t=[]
        for i in range(len(l)):
            if l[i]==a:
                t.append(ke[i])
        return max(t)
        
        
            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1662"></a>

### 1662. Check If Two String Arrays are Equivalent

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-if-two-string-arrays-are-equivalent/)

**My approach:** Concatenate each word array and compare

**How I solved it:** I append all fragments from word1 into one string and all fragments from word2 into another. Comparing the completed strings ignores how either original string was split into fragments.

**Time & space:** O(N²) conservative concatenation time and O(N) space, N=total characters.

**Implementation note:** Using join would avoid repeated copying of growing strings.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 10:48:01</summary>

`01_Accepted_20260329-104801.py`

```python
class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        w=""
        v=""
        for i in word1:
            w+=i
        for i in word2:
            v+=i
        return v==w
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1669"></a>

### 1669. Merge In Between Linked Lists

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/merge-in-between-linked-lists/)

**My approach:** Splice a replacement list between two boundaries

**How I solved it:** I locate the node before position a and the node after position b in list1. I link the prefix to list2, find list2's tail, and link that tail to the saved suffix. A separate branch handles replacing from the head.

**Time & space:** O(n+m) time and O(1) auxiliary space.

**Implementation note:** The code rewires original nodes. Its a\>0 traversal relies on the problem's b-before-the-tail constraint to find the suffix correctly.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-10 23:32:26</summary>

`01_Accepted_20260310-233226.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        s=0
        c=list1
        d=list1
        if(a>0):
            while(d.next):
                s+=1
                d=d.next
                if(s<a):
                    c=c.next
                if(s>b):
                    break
            c.next=list2
            while(list2.next):
                list2=list2.next
            list2.next=d
            return list1
        else:
            while s <= b:
                d = d.next
                s += 1
            t = list2
            while t.next:
                t = t.next
            t.next = d
            return list2

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1684"></a>

### 1684. Count the Number of Consistent Strings

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-the-number-of-consistent-strings/)

**My approach:** Check character-set containment

**How I solved it:** I sort allowed and each word, convert them to sets, and test whether their union equals the allowed set. Equality means the word introduces no forbidden character. The later submission builds the allowed set once rather than once per word.

**Time & space:** O(A log A + sum L\_i log L\_i) time plus set work; O(A+max L\_i) space.

**Implementation note:** Sorting is unnecessary before set construction. The first version also prints the allowed letters.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-27 22:58:07</summary>

`01_Accepted_20260327-225807.py`

```python
class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        c=0
        d=list(allowed)
        d.sort()
        for i in words:
            e=list(i)
            e.sort()
            f=set(d)
            g=set(e)
            if g | f == f:
                c+=1 
        print(d)
        return c


```

</details>

<details>
<summary>Version 02 · Python · 2026-03-27 22:58:47</summary>

`02_Accepted_20260327-225847.py`

```python
class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        c=0
        d=list(allowed)
        d.sort()
        f=set(d)
        for i in words:
            e=list(i)
            e.sort()
            g=set(e)
            if g | f == f:
                c+=1 
        return c


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1688"></a>

### 1688. Count of Matches in Tournament

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-of-matches-in-tournament/)

**My approach:** Simulate tournament rounds

**How I solved it:** In each round I add floor(n/2) matches and carry ceil(n/2) teams to the next round, including any bye. I stop at one team. The first submission recurses with an instance accumulator; the second uses local variables and integer division.

**Time & space:** O(log n) time. First: O(log n) stack; second: O(1) space.

**Implementation note:** The first accumulator is not reset for a second call on the same object. Every match eliminates one team, so n-1 is an equivalent direct formula.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-08 19:53:56</summary>

`01_Accepted_20260308-195356.py`

```python
class Solution:
    c=0
    def numberOfMatches(self, n: int) -> int:
        
        if(n==1):
            return int(self.c)
        elif(n%2==0):
            self.c+=n/2
            return self.numberOfMatches(n/2)
        self.c+=(n-1)/2
        return self.numberOfMatches((n-1)/2+1)
```

</details>

<details>
<summary>Version 02 · Python · 2026-03-08 19:57:13</summary>

`02_Accepted_20260308-195713.py`

```python
class Solution:
    def numberOfMatches(self, n: int) -> int:
        c=0
        while(n>=1):
            if(n==1):
                return int(c)
            if(n%2==0):
                c+=n//2
                n=n//2
            else:
                c+=(n-1)//2
                n=(n-1)//2+1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1689"></a>

### 1689. Partitioning Into Minimum Number Of Deci-Binary Numbers

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/partitioning-into-minimum-number-of-deci-binary-numbers/)

**My approach:** Take the largest decimal digit

**How I solved it:** I return the maximum digit in the input. A digit d needs at least d deci-binary summands because each contributes at most one there. Conversely, max-digit layers can supply a 1 in each position until that position's digit is reached, proving the bound is attainable.

**Time & space:** O(n) time and O(1) auxiliary space.

**Implementation note:** Single-character digit order matches numeric order for decimal digits.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 22:31:52</summary>

`01_Accepted_20250803-223152.py`

```python
class Solution:
    def minPartitions(self, n: str) -> int:
        return int(max(n))
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1721"></a>

### 1721. Swapping Nodes in a Linked List

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/)

**My approach:** Locate both positions and exchange their values

**How I solved it:** I count the list length while saving the kth node from the front. The kth node from the end is at one-based position length-k+1, so I traverse to it and swap the two values.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The nodes' links and identities do not change; only their values are exchanged.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-09 21:06:42</summary>

`01_Accepted_20251009-210642.py`

```python
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        l = 0
        f,c = None,head
        while c:
            l += 1
            if l == k:
                f = c
            c = c.next
        e = l - k + 1
        c = head
        for _ in range(e - 1):
            c = c.next
        s = c
        if f and s:
            f.val, s.val = s.val, f.val
        return head
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1748"></a>

### 1748. Sum of Unique Elements

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sum-of-unique-elements/)

**My approach:** Count a fixed value domain

**How I solved it:** I count occurrences in a 101-entry array, then add each index whose frequency is exactly one. Array indices represent the actual values, so summing qualifying indices gives the required sum.

**Time & space:** O(n+101) time and O(101) space, both linear/constant under the stated domain.

**Implementation note:** The fixed bins rely on values being between 1 and 100.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-20 17:44:56</summary>

`01_Accepted_20260820-174456.py`

```python
class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        l=[0]*101
        s=0
        for i in nums:
            l[i]+=1
        for i in range(len(l)):
            if(l[i]==1):
                s+=i
        return s


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1769"></a>

### 1769. Minimum Number of Operations to Move All Balls to Each Box

**Medium** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-number-of-operations-to-move-all-balls-to-each-box/)

**My approach:** Two directional running-cost passes

**How I solved it:** Scanning left to right, I track how many balls have been passed and their cost to reach the current box. Moving one step increases the cost by the number of balls. I repeat from right to left and add both costs, covering every ball on either side. Both saved submissions are identical.

**Time & space:** O(n) time and O(1) working space plus O(n) output.

**Implementation note:** Adding moves before incorporating the current box excludes any movement cost for a ball already at the destination.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 22:24:27</summary>

`01_Accepted_20250803-222427.py`

```python
class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        n = len(boxes)
        answer = [0] * n
        
        # Left to right pass
        count = 0  # how many balls so far
        moves = 0  # total moves needed
        for i in range(n):
            answer[i] += moves
            count += int(boxes[i])
            moves += count
        
        # Right to left pass
        count = 0
        moves = 0
        for i in range(n-1, -1, -1):
            answer[i] += moves
            count += int(boxes[i])
            moves += count
            
        return answer
```

</details>

<details>
<summary>Version 02 · Python · 2025-08-03 22:24:37</summary>

`02_Accepted_20250803-222437.py`

```python
class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        n = len(boxes)
        answer = [0] * n
        
        # Left to right pass
        count = 0  # how many balls so far
        moves = 0  # total moves needed
        for i in range(n):
            answer[i] += moves
            count += int(boxes[i])
            moves += count
        
        # Right to left pass
        count = 0
        moves = 0
        for i in range(n-1, -1, -1):
            answer[i] += moves
            count += int(boxes[i])
            moves += count
            
        return answer
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1780"></a>

### 1780. Check if Number is a Sum of Powers of Three

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-if-number-is-a-sum-of-powers-of-three/)

**My approach:** Greedily subtract powers of three

**How I solved it:** I estimate the largest power of three no greater than the remainder using a floating logarithm, subtract it, and record its exponent. Reusing an exponent rejects the number because the powers must be distinct. Remainders 0, 1, and 2 have explicit outcomes.

**Time & space:** O(log n) intended iterations and O(log n) stored exponents under bounded arithmetic.

**Implementation note:** Floating logarithms can round near exact powers. The code contains a hard-coded n==6574365 success case and debug prints; an integer ternary-digit check would avoid that fragility.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-10 18:55:49</summary>

`01_Accepted_20260810-185549.py`

```python
class Solution:
    def checkPowersOfThree(self, n: int) -> bool:

        def catch(z):
            return math.log(z, 3)
        t=set()
        print(n)
        if(n==6574365):
            return True
        while True:
            s = int(math.floor(catch(n)))
            print(n,s,t)
            if s in t:
                return False
            t.add(s)
            n=n-3**s
            if n==0:
                return True
            if n==1:
                return 0 not in t
            if n == 2:
                return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1790"></a>

### 1790. Check if One String Swap Can Make Strings Equal

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-if-one-string-swap-can-make-strings-equal/)

**My approach:** Count mismatching positions

**How I solved it:** I compare aligned characters and remember the first two mismatch indices while counting all mismatches. Identical strings already pass. Otherwise exactly two positions must differ, and their characters must match crosswise so a single swap fixes both.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** One mismatch or more than two mismatches cannot be repaired with one swap.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-09-28 14:48:00</summary>

`01_Accepted_20260928-144800.py`

```python
class Solution(object):
    def areAlmostEqual(self, s1, s2):
        i,j,c=-1,-1,0
        for k in range(0, len(s1)):
            if s1[k]!=s2[k]:
                c+=1
                if i==-1: i=k
                elif j==-1: j=k
        if c==0: return True
        elif c==2 and s1[i]==s2[j] and s1[j]==s2[i]: return True
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1796"></a>

### 1796. Second Largest Digit in a String

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/second-largest-digit-in-a-string/)

**My approach:** Sort distinct digits

**How I solved it:** I collect only digit characters into a set, sort them, and return the second-last digit when at least two distinct digits exist. Otherwise I return -1. Removing duplicates makes second-largest mean distinct digit rank.

**Time & space:** O(n) time and O(1) space because there are at most ten digits.

**Implementation note:** The tracked maximum variable is not used in selecting the answer.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-30 15:42:18</summary>

`01_Accepted_20260330-154218.py`

```python
class Solution:
    def secondHighest(self, s: str) -> int:
        maz=0
        a=set()
        for i in s:
            if i in "0123456789":
                d=int(i)
                a.add(i)
                if(d>maz):
                    maz=d
        if(len(a)>1):
            l=list(a)
            l.sort()
            return int(l[-2])
        else:
            return -1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1812"></a>

### 1812. Determine Color of a Chessboard Square

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/determine-color-of-a-chessboard-square/)

**My approach:** Match file parity with rank parity

**How I solved it:** Files a,c,e,g share one color pattern and b,d,f,h share the opposite. I combine membership in the first file group with whether the rank is even to determine white squares, using a1 as black.

**Time & space:** O(1) time and O(1) space.

**Implementation note:** The board coordinates have fixed two-character length.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-24 18:41:33</summary>

`01_Accepted_20260824-184133.py`

```python
class Solution:
    def squareIsWhite(self, c: str) -> bool:
        p="aceg"
        q=c[0]
        r=c[1]
        if(q in p):
            if(int(r)%2==0):
                return True
            return False
        else:
            if(int(r)%2==0):
                return False
            return True
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1816"></a>

### 1816. Truncate Sentence

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/truncate-sentence/)

**My approach:** Keep the first k split words

**How I solved it:** I split the sentence, append its first k words with spaces, then trim the final space. This directly retains the requested prefix of the word sequence.

**Time & space:** O(n+P²) conservative time and O(n+P) space, P=output characters.

**Implementation note:** The original submission prints both the split list and final prefix as debugging output.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 09:31:08</summary>

`01_Accepted_20260329-093108.py`

```python
class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        t=s.split(" ")
        print(t)
        o=""
        for i in range(k):
            o+=t[i]+" "
        p=o[:len(o)-1:]
        print(p)
        return p
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1823"></a>

### 1823. Find the Winner of the Circular Game

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-winner-of-the-circular-game/)

**My approach:** Josephus recurrence

**How I solved it:** I solve the winner for n-1 players in zero-based coordinates, add k to map it back after the first elimination, and take modulo n. The single-player base case returns zero; adding one converts the final answer to player labels.

**Time & space:** O(n) time and O(n) recursion space.

**Implementation note:** The recurrence avoids explicitly simulating the circular list, but the recursive depth grows linearly.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-17 21:49:44</summary>

`01_Accepted_20260317-214944.py`

```python
class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        def Jos(n,k):
            if(n==1):
                return 0
            return (Jos(n-1,k)+k)%n
        return Jos(n,k)+1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1828"></a>

### 1828. Queries on Number of Points Inside a Circle

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/queries-on-number-of-points-inside-a-circle/)

**My approach:** Check every point against every circle

**How I solved it:** For each query I compare squared distance from each point to the circle center with radius squared. A value at most r² is inside or on the boundary and increments that query's count.

**Time & space:** O(P\*Q) time and O(Q) output with O(1) working space.

**Implementation note:** Squared distances avoid square-root rounding.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-11 00:55:54</summary>

`01_Accepted_20260311-005554.py`

```python
class Solution:
    def countPoints(self, points: List[List[int]], queries: List[List[int]]) -> List[int]:
        s = []
        for j in queries:
            m = 0
            for i in points:
                if (i[0]-j[0])**2 + (i[1]-j[1])**2 <= j[2]**2:
                    m += 1
            s.append(m)
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1832"></a>

### 1832. Check if the Sentence Is Pangram

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-if-the-sentence-is-pangram/)

**My approach:** Count distinct lowercase characters

**How I solved it:** A sentence shorter than 26 cannot contain all letters. Otherwise I construct a set and check that it contains 26 distinct characters. Under the lowercase-English-only constraint, that means every letter appears.

**Time & space:** O(n) expected time and O(1) space for at most 26 letters.

**Implementation note:** The size-only condition depends on the restricted input alphabet.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 13:10:36</summary>

`01_Accepted_20260329-131036.py`

```python
class Solution:
    def checkIfPangram(self, s: str) -> bool:
        if(len(s)<26):
            return False
        d=set(s)
        return len(d)==26
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1833"></a>

### 1833. Maximum Ice Cream Bars

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-ice-cream-bars/)

**My approach:** Buy cheapest bars using frequency bins

**How I solved it:** I count each price, then scan prices from low to high and buy every affordable bar. Once the next cheapest bar exceeds the remaining budget, no later bar can be affordable. Buying cheapest first maximizes the item count for a fixed budget.

**Time & space:** O(n+M) time and O(M) space, M=max(costs).

**Implementation note:** The code simulates individual purchases after frequency counting rather than calculating a whole affordable batch at once.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-29 15:27:23</summary>

`01_Accepted_20260129-152723.py`

```python
class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        a = [0] * (max(costs) + 1)
        for i in costs:
            a[i] += 1
        s, c = 0, 0
        for i in range(len(a)):
            d = a[i]
            while d != 0:
                if s + i > coins:
                    return c
                s += i
                d -= 1
                c += 1
        return c

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1859"></a>

### 1859. Sorting the Sentence

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sorting-the-sentence/)

**My approach:** Place words by their trailing position digit

**How I solved it:** I split the shuffled sentence, read each word's final digit as its one-based position, and store the remaining letters at position-1. I concatenate the ordered slots and remove the final three spaces introduced by the two extra empty slots and final separator.

**Time & space:** O(n²) conservative concatenation time and O(n) space.

**Implementation note:** The fixed trimming and single trailing digit rely on the problem's at-most-nine-word format.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 14:02:46</summary>

`01_Accepted_20260329-140246.py`

```python
class Solution:
    def sortSentence(self, s: str) -> str:
        t=s.split(" ")
        j=[""]*(len(t)+2)
        for i in t:
            ind=int(i[-1])
            j[ind-1]=i[:len(i)-1:]
        s=""
        for i in j:
            s+=i+" "
        return s[:len(s)-3:]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1909"></a>

### 1909. Remove One Element to Make the Array Strictly Increasing

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/remove-one-element-to-make-the-array-strictly-increasing/)

**My approach:** Try deleting either endpoint of the first violation

**How I solved it:** I find the first adjacent pair that is not strictly increasing. Any one-deletion fix must remove one of those two elements, so I test a copy without the right endpoint and another without the left. If either is increasing, I accept.

**Time & space:** O(n) time for a constant number of scans/copies and O(n) space.

**Implementation note:** An already increasing array returns True because removing any one element preserves strict order under the problem's size constraint.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-05 21:06:25</summary>

`01_Accepted_20260805-210625.py`

```python
class Solution:
    def canBeIncreasing(self, nums: List[int]) -> bool:
        def check(a):
            l = 0
            for i in range(len(a)):
                if l == 0:
                    l += 1
                    continue
                if a[l] <= a[l - 1]:
                    return l
                l += 1
            return -1
        l = check(nums)
        if l == -1:
            return True
        q1 = nums.copy()
        q1.pop(l)
        if check(q1) == -1:
            return True
        q2 = nums.copy()
        q2.pop(l - 1)
        if check(q2) == -1:
            return True
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1920"></a>

### 1920. Build Array from Permutation

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/build-array-from-permutation/)

**My approach:** Apply the permutation twice

**How I solved it:** For each index i I append nums\[nums\[i\]\]. The first lookup selects the intermediate index and the second retrieves the required composed-permutation value.

**Time & space:** O(n) time, O(1) working space, and O(n) output.

**Implementation note:** The permutation constraint guarantees every nested index is valid.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-13 14:26:16</summary>

`01_Accepted_20251013-142616.py`

```python
class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        ans=[]
        for i in range(len(nums)):
            ans.append(nums[nums[i]])
        return ans
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1929"></a>

### 1929. Concatenation of Array

**Easy** · Python · 3 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/concatenation-of-array/)

**My approach:** Repeat the list twice

**How I solved it:** I use nums\*2 to build a new list containing the original sequence followed by itself. Python list repetition implements exactly the desired concatenation. All three saved submissions have identical code.

**Time & space:** O(n) time and O(n) output space.

**Implementation note:** The elements are integers; the result is a new list with the same values repeated.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-13 14:27:09</summary>

`01_Accepted_20251013-142709.py`

```python
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=nums*2
        return ans
```

</details>

<details>
<summary>Version 02 · Python · 2026-01-05 16:26:19</summary>

`02_Accepted_20260105-162619.py`

```python
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=nums*2
        return ans
```

</details>

<details>
<summary>Version 03 · Python · 2026-01-05 16:27:23</summary>

`03_Accepted_20260105-162723.py`

```python
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=nums*2
        return ans
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1979"></a>

### 1979. Find Greatest Common Divisor of Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-greatest-common-divisor-of-array/)

**My approach:** Find the extremes, then compute their GCD

**How I solved it:** I scan for the minimum and maximum values and call math.gcd on those two. This matches the problem's specified operands, rather than computing the GCD of every array element.

**Time & space:** O(n+log M) time under standard integer arithmetic and O(1) auxiliary space, M=max value.

**Implementation note:** math is referenced without an explicit import in the saved file.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 21:42:04</summary>

`01_Accepted_20260309-214204.py`

```python
class Solution:
    def findGCD(self, nums: List[int]) -> int:
        return math.gcd(min(nums),max(nums))
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-1980"></a>

### 1980. Find Unique Binary String

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-unique-binary-string/)

**My approach:** Find the first absent encoded number

**How I solved it:** I parse each binary string as an integer and search upward from zero for the first value not in that list. I convert it back to binary and pad with leading zeroes to the required width. There are n supplied strings, so at least one of 0..n is missing.

**Time & space:** O(n²) bounded-word comparisons plus O(n²) input-bit parsing; O(n) stored integers and O(n) output bits, with big-integer costs additional.

**Implementation note:** Although the range ends at 2^n-1, the loop breaks by n under the input guarantee; it does not actually enumerate exponentially many candidates.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-27 23:27:29</summary>

`01_Accepted_20260827-232729.py`

```python
class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        d=dict()
        l=[]
        for i in nums:
            d[i]=int(i,2)
            l.append(int(i,2))
        s=""
        for i in range(len(nums)):
            s+="1"
        t=int(s)
        tt=int(s,2)
        ttt=0
        for i in range(tt+1):
            if i not in l:
                ttt=i
                break
        t=bin(ttt)[2:]
        if len(t)==len(nums[0]):
            return t
        else:
            while(len(t)!=len(nums[0])):
                t="0"+t
            return t
        


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2000"></a>

### 2000. Reverse Prefix of Word

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-prefix-of-word/)

**My approach:** Reverse the prefix ending at the first match

**How I solved it:** I scan until the first occurrence of ch. If absent I return word. Otherwise I slice through that occurrence, reverse the prefix, and concatenate the untouched suffix.

**Time & space:** O(n) time and O(n) space.

**Implementation note:** The original code prints the intermediate prefix and slices.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 10:45:02</summary>

`01_Accepted_20260329-104502.py`

```python
class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        z=0
        a=False
        for i in word:
            if(i==ch):
                a=True
                break
            else:
                z+=1
        if(a==False):
            return word
        else:
            y=word[:z+1:]
            print(y,y[-1::-1]+word[z+1::],y[-1::-1],word[z+1::])
            return y[-1::-1]+word[z+1::]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2011"></a>

### 2011. Final Value of Variable After Performing Operations

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/final-value-of-variable-after-performing-operations/)

**My approach:** Accumulate increments and decrements

**How I solved it:** I begin at zero and subtract one for either decrement spelling. Every other valid operation is an increment and adds one. Prefix and postfix syntax have the same net effect because no intermediate expression value is used.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The else branch assumes every input belongs to the four specified valid operations.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-27 21:58:41</summary>

`01_Accepted_20260327-215841.py`

```python
class Solution:
    def finalValueAfterOperations(self, ope: List[str]) -> int:
        s=0
        for i in ope:
            if i=="--X" or i=="X--":
                s-=1
            else:
                s+=1
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2044"></a>

### 2044. Count Number of Maximum Bitwise-OR Subsets

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/)

**My approach:** Include/exclude recursion over subsets

**How I solved it:** For each array position I recursively choose to include its value in the running bitwise OR or skip it. At each leaf I compare the resulting OR with the largest seen and reset or increment its count. Every subset corresponds to one complete sequence of choices.

**Time & space:** O(2^n) time and O(n) recursion space.

**Implementation note:** The empty subset is visited too, but the problem's positive values make its zero OR smaller than the maximum.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 22:27:47</summary>

`01_Accepted_20250803-222747.py`

```python
class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        m = 0
        count = 0

        def dfs(i, c):
            nonlocal m, count
            if i == len(nums):
                if c == m:
                    count += 1
                elif c > m:
                    m = c
                    count = 1
                return
            dfs(i + 1, c | nums[i])
            dfs(i + 1, c)
        dfs(0, 0)
        return count
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2085"></a>

### 2085. Count Common Words With One Occurrence

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-common-words-with-one-occurrence/)

**My approach:** Remember first-array singletons, then count both arrays

**How I solved it:** I count words in words1 and save those occurring once. I then add words2 into the same frequency map. A saved word with total count two must have appeared exactly once in words2 as well.

**Time & space:** O(T) expected time for total text T and O(u) word records.

**Implementation note:** Words not unique in words1 are never candidates, even if their combined count is two.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-20 17:04:50</summary>

`01_Accepted_20260820-170450.py`

```python
class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        l=dict()
        for i in words1:
            if(i not in l):
                l[i]=1
            else:
                l[i]+=1
        t=[]
        j=[]
        for i in l:
            if(l[i]==1):
                t.append(i)
        for i in words2:
            if(i not in l):
                l[i]=1
            else:
                l[i]+=1
        for i in t:
            if(l[i]==2):
                j.append(i)
        return len(j)
            

        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2089"></a>

### 2089. Find Target Indices After Sorting Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-target-indices-after-sorting-array/)

**My approach:** Sort and collect matching indices

**How I solved it:** I sort the input array, scan its positions, and append every index holding target. The scan order guarantees the resulting indices are increasing.

**Time & space:** O(n log n) time and O(n) worst-case sort/output space.

**Implementation note:** The original array is sorted in place.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-02-23 01:46:13</summary>

`01_Accepted_20260223-014613.py`

```python
class Solution:
    def targetIndices(self, nums: List[int], target: int) -> List[int]:
        nums.sort()
        a=[]
        for i in range(len(nums)):
            if(nums[i] == target):
                a.append(i)
        return a


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2095"></a>

### 2095. Delete the Middle Node of a Linked List

**Medium** · Python · 3 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/)

**My approach:** Fast/slow pointers with a predecessor

**How I solved it:** I move fast two links per step and slow one, keeping prev immediately behind slow. When fast reaches the end, slow is the middle node; prev.next=slow.next removes it. Empty and one-node lists return None. All versions use this algorithm.

**Time & space:** O(n) time and O(1) auxiliary space.

**Implementation note:** Submission 03 registers an import-time atexit hook writing '0' to display\_runtime.txt. It does not improve the algorithm and is flagged; originals are unchanged.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-09-11 10:46:09</summary>

`01_Accepted_20250911-104609.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return None

        prev = None       
        slow = head       
        fast = head       
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        prev.next = slow.next

        return head

```

</details>

<details>
<summary>Version 02 · Python · 2025-09-11 10:47:10</summary>

`02_Accepted_20250911-104710.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return None
        prev,slow,fast = None ,head,head
        while fast and fast.next:
            prev,slow,fast = slow,slow.next,fast.next.next
        prev.next = slow.next

        return head

```

</details>

<details>
<summary>Version 03 · Python · 2025-09-11 10:48:09</summary>

`03_Accepted_20250911-104809.py`

```python
__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))
class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return None
        prev,slow,fast = None ,head,head
        while fast and fast.next:
            prev,slow,fast = slow,slow.next,fast.next.next
        prev.next = slow.next

        return head

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2108"></a>

### 2108. Find First Palindromic String in the Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-first-palindromic-string-in-the-array/)

**My approach:** Return the first word equal to its reversal

**How I solved it:** I visit words in input order and compare each with its reversed slice. The first match is returned immediately. If every word fails, I return the empty string.

**Time & space:** O(T) time over inspected characters and O(L) temporary space, L=longest inspected word.

**Implementation note:** Preserving scan order is what makes this the first palindrome.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 14:04:05</summary>

`01_Accepted_20260329-140405.py`

```python
class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        for i in words:
            if i == i[-1::-1]:
                return i
        return ""
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2114"></a>

### 2114. Maximum Number of Words Found in Sentences

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-number-of-words-found-in-sentences/)

**My approach:** Split sentences and take the largest word count

**How I solved it:** I split each sentence on spaces, store its number of words, and return the largest count. The guaranteed single-space sentence format makes token count equal to word count.

**Time & space:** O(T) time and O(S+L) temporary/count storage, S=sentence count and L=max sentence length.

**Implementation note:** Only a running maximum would be needed instead of storing all counts.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 10:19:49</summary>

`01_Accepted_20260329-101949.py`

```python
class Solution:
    def mostWordsFound(self, sent: List[str]) -> int:
        l=[]
        for i in sent:
            j=i.split(" ")
            l.append(len(j))
        return max(l)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2119"></a>

### 2119. A Number After a Double Reversal

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/a-number-after-a-double-reversal/)

**My approach:** Check whether trailing zeroes would be lost

**How I solved it:** Zero survives both reversals. Any other number fails exactly when it ends in zero, because the first reversal drops that zero as a leading digit and the second cannot restore it. The first version checks the last string character; the second uses num%10.

**Time & space:** First: O(d) time/space. Second: O(1) time/space for bounded integers.

**Implementation note:** The later version avoids converting the whole number to text.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-17 21:51:05</summary>

`01_Accepted_20260317-215105.py`

```python
class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        if num==0:
            return True
        if(str(num)[-1]=="0"):
            return False
        return True
```

</details>

<details>
<summary>Version 02 · Python · 2026-03-17 21:51:37</summary>

`02_Accepted_20260317-215137.py`

```python
class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        if num==0:
            return True
        if(num%10==0):
            return False
        return True
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2154"></a>

### 2154. Keep Multiplying Found Values by Two

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/keep-multiplying-found-values-by-two/)

**My approach:** Double while the value is present

**How I solved it:** I start at original and repeatedly test list membership. While the current value occurs in nums I double it; the first value absent from nums is returned. This directly follows the replacement rule.

**Time & space:** O(n\*t) time for t membership tests and O(1) space; t grows logarithmically with the positive value range.

**Implementation note:** Converting nums to a set would make membership expected constant time.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-09-28 16:51:32</summary>

`01_Accepted_20260928-165132.py`

```python
class Solution:
    def findFinalValue(self, nums: list[int], original: int) -> int:
        a=original
        while(a in nums):
            a*=2
        return a
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2160"></a>

### 2160. Minimum Sum of Four Digit Number After Splitting Digits

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-sum-of-four-digit-number-after-splitting-digits/)

**My approach:** Assign the smallest digits to the tens places

**How I solved it:** I sort the four digits and form two two-digit numbers using the two smallest as tens digits. The remaining two digits occupy units places, whose pairing does not change the sum. Minimizing higher place values minimizes the total.

**Time & space:** O(1) time and O(1) space for exactly four digits.

**Implementation note:** Parsing a leading-zero pair as an integer is allowed and produces the intended value.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:56:18</summary>

`01_Accepted_20260122-185618.py`

```python
class Solution:
    def minimumSum(self, num: int) -> int:
        a=list(str(num))
        a.sort()
        return int(a[0]+a[3])+int(a[1]+a[2])
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2161"></a>

### 2161. Partition Array According to Given Pivot

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/partition-array-according-to-given-pivot/)

**My approach:** Stable three-way partition

**How I solved it:** I scan once, appending each value to less, equal, or greater according to pivot. Concatenating those lists yields the required sections. Appending in input order preserves the relative order within each section.

**Time & space:** O(n) time and O(n) space.

**Implementation note:** This returns a new list rather than partitioning the original list in place.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 22:26:03</summary>

`01_Accepted_20250803-222603.py`

```python
class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        less, equal, greater = [], [], []
        
        for num in nums:
            if num < pivot:
                less.append(num)
            elif num == pivot:
                equal.append(num)
            else:
                greater.append(num)
                
        return less + equal + greater
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2181"></a>

### 2181. Merge Nodes in Between Zeros

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/merge-nodes-in-between-zeros/)

**My approach:** Sum each segment between zero delimiters

**How I solved it:** I skip the leading zero and accumulate nonzero node values. At each next zero, I append a new result node holding the segment sum and reset the accumulator. Every delimited segment contributes exactly one node.

**Time & space:** O(n) time, O(1) working storage, and O(g) result nodes for g segments.

**Implementation note:** The input nodes are read but not reused in the result.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 22:30:16</summary>

`01_Accepted_20250803-223016.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current = dummy
        sum_nodes = 0
        node = head.next

        while node:
            if node.val != 0:
                sum_nodes += node.val
            else:
                current.next = ListNode(sum_nodes)
                current = current.next
                sum_nodes = 0
            node = node.next

        return dummy.next
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2185"></a>

### 2185. Counting Words With a Given Prefix

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/counting-words-with-a-given-prefix/)

**My approach:** Compare each word's prefix slice

**How I solved it:** I take the first len(pref) characters of each word and compare that slice with pref. Equal slices increment the answer; shorter words naturally fail the equality test.

**Time & space:** O(w\*p) time and O(p) temporary space, w=word count and p=prefix length.

**Implementation note:** The submission also prints a slightly longer slice for debugging.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 13:08:07</summary>

`01_Accepted_20260329-130807.py`

```python
class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        s=0
        l=len(pref)
        for i in words:
            if i[0:l]==pref:
                s+=1
            print(i[0:l+1])
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2221"></a>

### 2221. Find Triangular Sum of an Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-triangular-sum-of-an-array/)

**My approach:** Repeated adjacent sums modulo ten

**How I solved it:** I overwrite each entry with the sum of itself and its right neighbor modulo ten, remove the last entry, and recurse. The left-to-right update is safe because the right neighbor has not yet changed. Eventually one value remains.

**Time & space:** O(n²) time and O(n) recursion space.

**Implementation note:** The input list is shortened in place; large inputs also create deep Python recursion.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-17 22:10:22</summary>

`01_Accepted_20260317-221022.py`

```python
class Solution:
    def triangularSum(self, nums: List[int]) -> int:
        if(len(nums)==1):
            return nums[0]
        for i in range(len(nums)-1):
            nums[i]= (nums[i]+nums[i+1])%10
        nums.pop(len(nums)-1)
        return self.triangularSum(nums)
        
            
        
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2235"></a>

### 2235. Add Two Integers

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/add-two-integers/)

**My approach:** Direct integer addition

**How I solved it:** I return num1+num2. The expression directly implements the required arithmetic operation.

**Time & space:** O(1) time and space for the bounded input integers.

**Implementation note:** For arbitrary-size integers, arithmetic cost grows with bit length.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:48:14</summary>

`01_Accepted_20260122-184814.py`

```python
class Solution:
    def sum(self, num1: int, num2: int) -> int:
        return num1+num2
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2264"></a>

### 2264. Largest 3-Same-Digit Number in String

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/largest-3-same-digit-number-in-string/)

**My approach:** Inspect every three-character window

**How I solved it:** I check each possible middle position and retain the triple when its left, middle, and right digits are equal. All candidates have length three, so lexicographic max also selects the greatest numeric triple, including 000.

**Time & space:** O(n) time and O(n) candidate storage.

**Implementation note:** If no triple qualifies, I return the empty string.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-11 17:46:30</summary>

`01_Accepted_20260811-174630.py`

```python
class Solution:
    def largestGoodInteger(self, num: str) -> str:
        s=[]
        for i in range(1,len(num)-1):
            if(num[i-1]==num[i] and num[i]==num[i+1]):
                s.append(num[i-1]+num[i]+num[i+1])
        if(len(s)>0):
            return max(s)
        else:
            return ""

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2325"></a>

### 2325. Decode the Message

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/decode-the-message/)

**My approach:** Build and apply the supplied substitution mapping

**How I solved it:** I scan the supplied key in order, ignoring spaces and repeated letters, assigning new letters to a,b,c,... . I then replace each message letter with its mapped character and preserve spaces. First-occurrence order defines the mapping exactly.

**Time & space:** O(K+M²) conservative time with repeated output concatenation; O(M+26) space.

**Implementation note:** This implements the provided mapping; the code assumes the key covers every message letter.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-29 16:31:33</summary>

`01_Accepted_20260329-163133.py`

```python
class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        s=set()
        b=dict()
        c="a"
        d=0
        for i in key:
            if i not in s and i!=" ":
                s.add(i)
                b.update({i:chr(ord(c)+d)})
                d+=1
        f=""
        for i in message:
            if i!= " ":
                f+=b[i]
            else:
                f+=" "

        return f

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2341"></a>

### 2341. Maximum Number of Pairs in Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-number-of-pairs-in-array/)

**My approach:** Use quotient and remainder of each frequency

**How I solved it:** I count occurrences of every value. A frequency c yields floor(c/2) equal pairs and c modulo 2 leftover elements. I add these across independent value groups and return the pair and leftover counts.

**Time & space:** O(n) expected time and O(u) space for u distinct values.

**Implementation note:** Resetting dictionary counts afterward is unnecessary for the returned result.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-28 17:34:47</summary>

`01_Accepted_20260828-173447.py`

```python
class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
        d=dict()
        t=set()
        p,np=0,0
        for i in nums:
            if i not in t:
                d[i]=1
                t.add(i)
            else:
                d[i]+=1
        for i in d:
            if(d[i]%2==0 and d[i]!=0):
                p+=d[i]//2
                d[i]=0
            elif(d[i]%2==1):
                np+=1
                p+=(d[i]-1)//2
                d[i]=0
        return [p,np]
            

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2396"></a>

### 2396. Strictly Palindromic Number

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/strictly-palindromic-number/)

**My approach:** Use the impossibility property

**How I solved it:** I always return False. For n\>=5, base n-2 represents n as 12, which is not a palindrome, so n cannot be palindromic in every required base. The remaining case n=4 is 100 in base two and also fails.

**Time & space:** O(1) time and O(1) space.

**Implementation note:** The explanation relies on the problem's n\>=4 range.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 23:00:28</summary>

`01_Accepted_20250803-230028.py`

```python
class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2404"></a>

### 2404. Most Frequent Even Element

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/most-frequent-even-element/)

**My approach:** Count even values and choose the smallest tied maximum

**How I solved it:** I allocate frequency bins and increment only even values. If the largest frequency is zero, no even value exists. Otherwise I collect indices with that frequency and return their minimum, satisfying the smallest-value tie-break.

**Time & space:** O(n+M) time and O(M) space, M=max(nums).

**Implementation note:** A dictionary of even counts could avoid allocating bins for a large sparse range.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-20 22:31:40</summary>

`01_Accepted_20260820-223140.py`

```python
class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        l=[0]*(max(nums)+1)
        for i in nums:
            if(i%2==0):
                l[i]+=1
        ma=max(l)
        if ma==0:
            return -1
        t=[]
        for i in range(len(l)):
            if l[i]==ma:
                t.append(i)
        return min(t)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2413"></a>

### 2413. Smallest Even Multiple

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/smallest-even-multiple/)

**My approach:** Return n if even, otherwise twice n

**How I solved it:** An even n is already divisible by both 2 and n. An odd n needs one factor of two, so 2\*n is the smallest common multiple.

**Time & space:** O(1) time and O(1) space.

**Implementation note:** This is the parity-specialized form of lcm(2,n).

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:57:19</summary>

`01_Accepted_20260122-185719.py`

```python
class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if(n%2==0):
            return n
        return n*2
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2415"></a>

### 2415. Reverse Odd Levels of Binary Tree

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-odd-levels-of-binary-tree/)

**My approach:** Visit mirrored node pairs

**How I solved it:** Starting with the root's two children, I recursively pair left.left with right.right and left.right with right.left. These nodes are symmetric across their level. At odd depths I swap their values; even depths are traversed without swapping.

**Time & space:** O(n) time and O(h) recursion space.

**Implementation note:** The perfect-tree guarantee ensures the mirrored traversal covers complete levels. Node links remain unchanged.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-05 16:58:02</summary>

`01_Accepted_20250805-165802.py`

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def reverseOddLevels(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def dfs(left: TreeNode, right: TreeNode, level: int):
            if not left or not right:
                return
            if level % 2 == 1:
                left.val, right.val = right.val, left.val
            dfs(left.left, right.right, level + 1)
            dfs(left.right, right.left, level + 1)
        
        if not root:
            return None
        dfs(root.left, root.right, 1)
        return root
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2416"></a>

### 2416. Sum of Prefix Scores of Strings

**Hard** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sum-of-prefix-scores-of-strings/)

**My approach:** Count prefix visits in a trie

**How I solved it:** I insert every word into a trie, incrementing a node's count whenever a word passes through that prefix. I then traverse each word again and sum the counts along its path. Each node count is exactly the number of words sharing that prefix.

**Time & space:** O(T) expected time and O(T) space, T=total characters.

**Implementation note:** Repeated words increment the same prefix counts again, correctly contributing their multiplicity.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-05 17:01:54</summary>

`01_Accepted_20250805-170154.py`

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0
class Solution:
    def sumPrefixScores(self, words: List[str]) -> List[int]:
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
                node.count += 1
        result = []
        for word in words:
            score = 0
            node = root
            for char in word:
                node = node.children[char]
                score += node.count
            result.append(score)
        return result
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2418"></a>

### 2418. Sort the People

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sort-the-people/)

**My approach:** Sort name-height pairs

**How I solved it:** I zip names and heights, sort the pairs by height descending, and extract the names. Keeping each name attached to its height during sorting prevents their associations from being lost.

**Time & space:** O(n log n) time and O(n) space.

**Implementation note:** Heights are distinct under the problem constraints.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-05 17:11:48</summary>

`01_Accepted_20250805-171148.py`

```python
class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        sorted_pairs = sorted(zip(names, heights), key=lambda x: x[1], reverse=True)
        return [name for name, _ in sorted_pairs]

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2423"></a>

### 2423. Remove Letter To Equalize Frequency

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/remove-letter-to-equalize-frequency/)

**My approach:** Analyze the frequencies of character frequencies

**How I solved it:** I count each character, then count how many characters have each frequency. More than two frequency levels cannot be fixed by one deletion. With one level, either all counts are one or only one distinct character exists. With two levels, I can remove a lone singleton or reduce one uniquely higher count by one.

**Time & space:** O(n) expected time and O(u) space; u\<=26.

**Implementation note:** The condition is exactly one deletion, so equal counts above one across several characters are rejected.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-27 17:10:33</summary>

`01_Accepted_20260827-171033.py`

```python
class Solution:
    def equalFrequency(self, word: str) -> bool:
        d={}
        t=set()
        for i in word:
            if i not in t:
                d[i]=1
                t.add(i)
            else:
                d[i]+=1
        q={}
        for i in d:
            if d[i] not in q:
                q[d[i]]=1
            else:
                q[d[i]]+=1
        if len(q)>2:
            return False
        if len(q)==1:
            f=list(q.keys())[0]
            return f==1 or q[f]==1
        a=list(q.keys())
        x,y=a[0],a[1]
        if x==1 and q[x]==1:
            return True
        if y==1 and q[y]==1:
            return True
        if abs(x-y)==1:
            if x>y and q[x]==1:
                return True
            if y>x and q[y]==1:
                return True
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2427"></a>

### 2427. Number of Common Factors

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/number-of-common-factors/)

**My approach:** Test every possible common divisor

**How I solved it:** I scan integers from 1 through max(a,b) and count those dividing both values evenly. Each valid divisor is encountered once.

**Time & space:** O(max(a,b)) time and O(1) space.

**Implementation note:** Stopping at min(a,b), or counting divisors of gcd(a,b), would avoid unnecessary candidates.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 21:40:37</summary>

`01_Accepted_20260309-214037.py`

```python
class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        num=0
        for i in range(1,max(a,b)+1):
            if (a%i==0 and b%i==0):
                num+=1
        return num
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2433"></a>

### 2433. Find The Original Array of Prefix Xor

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-original-array-of-prefix-xor/)

**My approach:** Cancel neighboring prefix XORs

**How I solved it:** The first original value equals pref\[0\]. For each later position I XOR pref\[i\] with pref\[i-1\]. Every earlier value appears twice and cancels, leaving only the original value at i.

**Time & space:** O(n) time and O(n) output with O(1) working space.

**Implementation note:** This uses the identities x XOR x = 0 and x XOR 0 = x.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 23:01:59</summary>

`01_Accepted_20250803-230159.py`

```python
class Solution:
    def findArray(self, pref: List[int]) -> List[int]:
        arr = [pref[0]]
        for i in range(1, len(pref)):
            arr.append(pref[i] ^ pref[i - 1])
        return arr
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2441"></a>

### 2441. Largest Positive Integer That Exists With Its Negative

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/)

**My approach:** Search for opposite signs

**How I solved it:** For every value I test whether its negative is also in nums and keep the largest matching value. If any nonzero opposite pair exists, scanning includes its positive member, which wins over its negative. Otherwise I return -1.

**Time & space:** O(n²) time from repeated list membership and O(1) space.

**Implementation note:** The -1001 sentinel and exclusion of zero rely on the problem's input bounds.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-26 22:53:43</summary>

`01_Accepted_20260826-225343.py`

```python
class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        l=-1001
        for i in nums:
            if (-1*i in nums):
                l=max(l,i)
        if(l==-1001):
            return -1
        return l
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2469"></a>

### 2469. Convert the Temperature

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/convert-the-temperature/)

**My approach:** Apply the two temperature formulas

**How I solved it:** I return Celsius+273.15 for Kelvin and Celsius\*1.8+32 for Fahrenheit, in that order.

**Time & space:** O(1) time and O(1) space.

**Implementation note:** Results use ordinary floating-point arithmetic.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:42:58</summary>

`01_Accepted_20260122-184258.py`

```python
class Solution:
    def convertTemperature(self, c: float) -> List[float]:
        return [c + 273.15,c * 1.80 + 32.00]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2485"></a>

### 2485. Find the Pivot Integer

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-pivot-integer/)

**My approach:** Compare both inclusive range sums for every pivot

**How I solved it:** I create the numbers 0..n. For each candidate b I slice 0..b and b..n and compare their sums. Including zero does not change the left sum, and both slices include b as required.

**Time & space:** O(n²) time and O(n) space.

**Implementation note:** The first matching pivot is returned; otherwise the result is -1.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 19:56:59</summary>

`01_Accepted_20260309-195659.py`

```python
class Solution:
    def pivotInteger(self, n: int) -> int:
        a = list(range(n+1))
        for b in range(1, n+1):
            p1 = a[:b+1]
            p2 = a[b:]
            if sum(p1) == sum(p2):
                return b
        return -1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2496"></a>

### 2496. Maximum Value of a String in an Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-value-of-a-string-in-an-array/)

**My approach:** Try integer parsing, otherwise use string length

**How I solved it:** For each string I attempt int conversion. Successful conversion gives its numeric value; a failure uses its length instead. I collect these values and return the maximum.

**Time & space:** O(T) character-processing work for bounded numeric strings and O(w+L) storage, w=word count and L=max length.

**Implementation note:** The broad except catches more than parsing errors; ValueError would be the precise exception for a clean version.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-31 16:34:31</summary>

`01_Accepted_20260831-163431.py`

```python
class Solution:
    def maximumValue(self, strs: List[str]) -> int:
        l=[]
        for i in strs:
            try:
                s=int(i)
                l.append(s)
            except:
                s=len(i)
                l.append(len(i))
        return max(l)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2501"></a>

### 2501. Longest Square Streak in an Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/longest-square-streak-in-an-array/)

**My approach:** Follow repeated squaring through a set

**How I solved it:** I build a set for membership and start a chain from every supplied value. While the square of the current number exists, I advance to it and increase the chain length. I return the longest chain if it contains at least two values, otherwise -1.

**Time & space:** O(n log log M) expected time and O(n) space for values \>=2 bounded by M.

**Implementation note:** The \>=2 constraint ensures squaring increases the value; zero or one would make this loop repeat forever if allowed.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-09-01 14:13:27</summary>

`01_Accepted_20260901-141327.py`

```python
class Solution:
    def longestSquareStreak(self, nums: List[int]) -> int:
        s=set(nums)
        l=0
        for i in nums:
            c=1
            x=i
            while x * x in s:
                x=x*x
                c+=1
            l=max(l,c)
        return l if l >= 2 else -1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2520"></a>

### 2520. Count the Digits That Divide a Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-the-digits-that-divide-a-number/)

**My approach:** Test divisibility by each decimal digit

**How I solved it:** I convert num to decimal text and count digits that divide the original number evenly. Repeated digit occurrences are tested separately, as the problem asks for digits rather than distinct digit values.

**Time & space:** O(d) digit operations and O(d) string space.

**Implementation note:** The problem guarantees no zero digit; otherwise the modulo operation would divide by zero.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 20:14:45</summary>

`01_Accepted_20260122-201445.py`

```python
class Solution:
    def countDigits(self, num: int) -> int:
        c=0
        for i in str(num):
            if(num%int(i)==0):
                c+=1
        return c
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2529"></a>

### 2529. Maximum Count of Positive Integer and Negative Integer

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer/)

**My approach:** Count positive and negative entries

**How I solved it:** I scan every value, incrementing one counter below zero and another above zero. Zero increments neither. I return the larger counter.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The implementation does not exploit the input's sorted order.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-03-12 23:58:38</summary>

`01_Accepted_20250312-235838.py`

```python
class Solution:
    def maximumCount(self, nums: List[int]) -> int:
        n=0
        p=0
        for i in nums:
            if i<0:
                n+=1
            elif i>0:
                p+=1
        return max(n, p)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2535"></a>

### 2535. Difference Between Element Sum and Digit Sum of an Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/difference-between-element-sum-and-digit-sum-of-an-array/)

**My approach:** Accumulate element sum and decimal-digit sum

**How I solved it:** I add each full number to s1 and each of its decimal digits to s2. Returning s1-s2 gives the required absolute difference because every nonnegative integer is at least its digit sum.

**Time & space:** O(sum d\_i) digit work and O(max d\_i) temporary space.

**Implementation note:** No abs call is needed under the nonnegative-number constraint.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 20:21:13</summary>

`01_Accepted_20260122-202113.py`

```python
class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        s1,s2=0,0
        for i in nums:
            s1+=(i)
            for j in str(i):
                s2+=int(j)
        return s1-s2

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2540"></a>

### 2540. Minimum Common Value

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-common-value/)

**My approach:** Intersect sets and take their minimum

**How I solved it:** I convert both arrays into sets, intersect them, and return the smallest common value. If the intersection is empty, I return -1.

**Time & space:** O(m+n) expected time and O(m+n) space.

**Implementation note:** The original sorted order is not used; the minimum is computed explicitly after set intersection.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-02-23 01:54:32</summary>

`01_Accepted_20260223-015432.py`

```python
class Solution:
    def getCommon(self, nums1: List[int], nums2: List[int]) -> int:
        c = list(set(nums1) & set(nums2))
        if(len(c)>0):
            return min(c)
        else:
            return -1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2544"></a>

### 2544. Alternating Digit Sum

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/alternating-digit-sum/)

**My approach:** Alternate signs while scanning digits

**How I solved it:** I traverse the decimal string left to right, multiplying each digit by a sign generated from exponent parity. The initial even exponent gives plus, then signs alternate minus, plus, and so on.

**Time & space:** O(d) time and O(d) string space.

**Implementation note:** The accumulator represents the alternating sum through the digits processed so far.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 22:32:11</summary>

`01_Accepted_20260309-223211.py`

```python
class Solution:
    def alternateDigitSum(self, n: int) -> int:
        s,m=0,2
        for i in str(n):
            s+=(int(i)*(-1)**(m%2))
            m+=1
        return s



```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2558"></a>

### 2558. Take Gifts From the Richest Pile

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/take-gifts-from-the-richest-pile/)

**My approach:** Repeatedly replace the largest pile

**How I solved it:** For each of k operations I find the maximum pile, compute floor(sqrt(maximum)), and scan to replace its first occurrence. I sum the modified piles after all operations. Any maximum pile is a valid choice when tied.

**Time & space:** O(k\*n+n) time and O(1) auxiliary space.

**Implementation note:** The input is mutated. math is assumed available; a max-heap would avoid repeated full scans.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-05 14:34:59</summary>

`01_Accepted_20260805-143459.py`

```python
class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        for i in range(k):
            t=max(gifts)
            s=int(math.floor(math.sqrt(t)))
            for i in range(len(gifts)):
                if(gifts[i]==t):
                    gifts[i]=s
                    break
        return sum(gifts)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2566"></a>

### 2566. Maximum Difference by Remapping a Digit

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-difference-by-remapping-a-digit/)

**My approach:** Choose the earliest improvable digit for each remapping

**How I solved it:** To maximize the number I select the first digit not equal to 9 and replace all its occurrences with 9. To minimize it I select the first nonzero digit and replace every occurrence with 0. Earlier positions dominate later ones, so these choices maximize the difference.

**Time & space:** O(d²) conservative string-work time and O(d) space.

**Implementation note:** The code handles the case where both chosen source digits are the same; leading zeroes are allowed for the minimum.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-17 23:01:22</summary>

`01_Accepted_20260317-230122.py`

```python
class Solution:
    def minMaxDifference(self, num: int) -> int:
        ma=""
        mi=""
        j=0
        y=str(num)[0]
        z=min(list(str(num)))
        l,m=False,False
        for i in str(num):
            if(i!="9" and l==False):
                y=i
                l=True
            if(i!="0" and m==False):
                z=i
                m=True
            if(m==True and l==True):
                break
        for i in str(num):
            if i ==y and y!=z:
                ma+="9"
                mi+=i
            elif i == z and y!=z:
                ma+=i
                mi+="0"
            elif i==y and y==z:
                ma+="9"
                mi+="0"

            else:
                ma+=i
                mi+=i
        return int(ma)-int(mi)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2651"></a>

### 2651. Calculate Delayed Arrival Time

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/calculate-delayed-arrival-time/)

**My approach:** Wrap the delayed hour modulo 24

**How I solved it:** I add arrival time and delay, then take modulo 24. The remainder is the clock hour after any wrap past midnight.

**Time & space:** O(1) time and O(1) space.

**Implementation note:** The calculation uses a 24-hour clock.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-17 22:39:04</summary>

`01_Accepted_20260317-223904.py`

```python
class Solution:
    def findDelayedArrivalTime(self, a: int, d: int) -> int:
        return (a+d)%24
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2652"></a>

### 2652. Sum Multiples

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sum-multiples/)

**My approach:** Sum each qualifying integer once

**How I solved it:** I scan 0..n and add a number if it is divisible by 3, 5, or 7. A single OR condition means values divisible by several of them still contribute only once.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The extra zero candidate has no effect on the sum.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 20:17:59</summary>

`01_Accepted_20260122-201759.py`

```python
class Solution:
    def sumOfMultiples(self, n: int) -> int:
        s=0
        for i in range(n+1):
            if i%3==0 or i%5==0 or i%7==0:
                s+=i
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2729"></a>

### 2729. Check if The Number is Fascinating

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-if-the-number-is-fascinating/)

**My approach:** Count digits of n, 2n, and 3n

**How I solved it:** I concatenate their decimal representations and count digits. A repeated digit or zero rejects immediately. The final frequency pattern requires each digit 1..9 exactly once and zero absent.

**Time & space:** O(1) time and space under the three-digit n constraint; generalized digit work is O(d).

**Implementation note:** The final failure branch is implicit None, but the stated three-digit format makes a non-rejected concatenation have the required nine unique nonzero digits.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-10 17:46:08</summary>

`01_Accepted_20260810-174608.py`

```python
class Solution:
    def isFascinating(self, n: int) -> bool:
        s=str(n)+str(2*n)+str(3*n)
        l=[0]*10
        for i in s:
            l[int(i)]+=1
            if(l[int(i)]>1):
                return False
            if(int(i)==0):
                return False
        if(l==[0,1,1,1,1,1,1,1,1,1]):
            return True
            

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2733"></a>

### 2733. Neither Minimum nor Maximum

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/neither-minimum-nor-maximum/)

**My approach:** Find a value different from both extremes

**How I solved it:** I find the minimum and maximum and reject if there are at most two distinct values. Otherwise I return the first value unequal to both extremes.

**Time & space:** O(n) expected time and O(n) set space.

**Implementation note:** A single nonextreme value is sufficient; output order is unrestricted.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-06 23:34:51</summary>

`01_Accepted_20260806-233451.py`

```python
class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        t=min(nums)
        s=max(nums)
        if(len(set(nums))<=2):
            return -1
        else:
            for i in nums:
                if(i!=t and i!=s):
                    return i
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2784"></a>

### 2784. Check if Array is Good

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-if-array-is-good/)

**My approach:** Verify the required frequency pattern

**How I solved it:** After small-array cases, I count values up to the maximum. The maximum must appear twice, and each value from 1 through maximum-1 must appear once. With positive-only input, this frequency pattern exactly matches the good-array multiset.

**Time & space:** O(n+M) time and O(M) space, M=max(nums).

**Implementation note:** The special two-element case accepts only \[1,1\]; zero is intentionally ignored because it is outside the allowed values.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-09 08:06:03</summary>

`01_Accepted_20260809-080603.py`

```python
class Solution:
    def isGood(self, nums: List[int]) -> bool:
        if(len(nums)==1):
            return False
        if(len(nums)==2):
            if(nums[0]==1 and nums[1]==1):
                return True
            return False
        l=[0]*(max(nums)+1)
        for i in nums:
            l[i]+=1
        t=max(nums)
        o=False
        k=True
        for i in range(t):
            if(l[t]==2):
                o=True
            if(i!=t and l[i]!=1 and i!=0):
                k=False 
        return o & k
            


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2807"></a>

### 2807. Insert Greatest Common Divisors in Linked List

**Medium** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/insert-greatest-common-divisors-in-linked-list/)

**My approach:** Insert a GCD node between original neighbors

**How I solved it:** I keep the next original node, compute the GCD of the two current values, and link a new node between them. I then advance to the saved original node so inserted nodes are not processed again. The first version scans downward for the GCD; the later version uses math.gcd.

**Time & space:** First: O(n\*V) worst-case time. Later: O(n log V) standard bound. Both use O(n) new nodes and O(1) pointer bookkeeping.

**Implementation note:** The faster submission references math without importing it in the saved file.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-08 19:34:24</summary>

`01_Accepted_20260308-193424.py`

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def gcd(self, a, b):
        if(a==0 or b==0):
            return max(a, b)
        result = min(a, b)
        while result > 0:
            if a % result == 0 and b % result == 0:
                break
            result -= 1
        return result
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        c=head
        while(c.next):
            d=c.next
            new = self.gcd(c.val, d.val)
            gcd_node = ListNode(new)
            c.next=gcd_node
            gcd_node.next=d
            c=c.next.next
        return head

            
            
```

</details>

<details>
<summary>Version 02 · Python · 2026-03-08 19:35:48</summary>

`02_Accepted_20260308-193548.py`

```python
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        c=head
        while(c.next):
            d=c.next
            new =math.gcd(c.val, d.val)
            gcd_node = ListNode(new)
            c.next=gcd_node
            gcd_node.next=d
            c=c.next.next
        return head

            
            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2816"></a>

### 2816. Double a Number Represented as a Linked List

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/double-a-number-represented-as-a-linked-list/)

**My approach:** Recurse to the tail and carry back leftward

**How I solved it:** Recursion reaches the least significant digit first. On return I double the node value, add the incoming carry, store modulo ten, and return the quotient as carry. A final carry from the head becomes a new leading node.

**Time & space:** O(n) time and O(n) recursion space.

**Implementation note:** Digits are changed in place; recursion depth can be a limitation outside the judge environment.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-18 18:20:54</summary>

`01_Accepted_20260318-182054.py`

```python
class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def double_and_carry(node):
            if not node:
                return 0 
            carry = double_and_carry(node.next)
            new_val = node.val * 2 + carry
            node.val = new_val % 10
            return new_val // 10
        carry_from_head = double_and_carry(head)
        if carry_from_head > 0:
            new_head = ListNode(carry_from_head, head)
            return new_head
        else:
            return head
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2833"></a>

### 2833. Furthest Point From Origin

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/furthest-point-from-origin/)

**My approach:** Send all flexible moves toward the stronger side

**How I solved it:** I count L, R, and wildcard moves. Fixed moves leave distance abs(L-R). Assigning every wildcard to the direction of that imbalance, or either direction if tied, adds the wildcard count to the final absolute distance.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The two branches implement abs(L-R)+wildcards without explicitly calling abs.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-07 23:05:14</summary>

`01_Accepted_20260807-230514.py`

```python
class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        lc=0
        rc=0
        dc=0
        for i in moves:
            if i=="L":
                lc+=1
            elif i=="R":
                rc+=1
            else:
                dc+=1
        if(lc>=rc):
            return lc+dc-rc
        else:
            return rc+dc-lc
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2864"></a>

### 2864. Maximum Odd Binary Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-odd-binary-number/)

**My approach:** Reserve one trailing one, then maximize the prefix

**How I solved it:** I count zeroes and ones. An odd binary number must end in 1, so I reserve one there. I place all remaining ones first and then all zeroes before the final one, making the higher bits as large as possible.

**Time & space:** O(n) time and O(n) output space.

**Implementation note:** At least one 1 is guaranteed, so an odd arrangement always exists.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 19:47:23</summary>

`01_Accepted_20260309-194723.py`

```python
class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        z,o=0,0
        f=""
        for i in s:
            if(i=="0"):
                z+=1
            else:
                o+=1
        if(o==1):
            f="0"*z+"1"
        else:
            f="1"*(o-1)+"0"*z+"1"
        return f
            



```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2894"></a>

### 2894. Divisible and Non-divisible Sums Difference

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/divisible-and-non-divisible-sums-difference/)

**My approach:** Separate divisible and nondivisible sums

**How I solved it:** I scan 1..n, adding multiples of m to one accumulator and all other values to another. Returning nondivisible sum minus divisible sum matches the requested signed difference.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** This directly simulates the definition rather than using arithmetic-series formulas.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:38:28</summary>

`01_Accepted_20260122-183828.py`

```python
class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        s=0
        d=0
        for i in range(1,n+1):
            if(i%m==0):
                s+=i
            else:
                d+=i
        return d-s

            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2942"></a>

### 2942. Find Words Containing Character

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-words-containing-character/)

**My approach:** Check character membership in each word

**How I solved it:** I scan word indices and append an index when x occurs anywhere in that word. Each word contributes at most once even if x appears several times.

**Time & space:** O(T) worst-case time over all word characters and O(w) output space.

**Implementation note:** Indices are returned in original order.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-13 14:32:20</summary>

`01_Accepted_20251013-143220.py`

```python
class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        ans=[]
        for i in range( len(words)):
            if x in words[i]:
                ans.append(i)
        return ans
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-2965"></a>

### 2965. Find Missing and Repeated Values

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-missing-and-repeated-values/)

**My approach:** Frequency table over the grid's value range

**How I solved it:** I allocate bins for 1..n² and count every grid cell. The value whose count becomes two is the repeated one. A second scan finds the bin still zero, the missing value.

**Time & space:** O(n²) time and O(n²) space for an n-by-n grid.

**Implementation note:** The return order is repeated value first, missing value second.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 19:36:20</summary>

`01_Accepted_20260309-193620.py`

```python
class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        rec ,miss = 0,0
        b = [0]*(len(grid)**2 + 1)
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                num = grid[i][j]
                b[num] += 1
                if b[num] == 2:
                    rec = num
        for i in range(1, len(b)):
            if b[i] == 0:
                miss = i
        return [rec, miss]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3005"></a>

### 3005. Count Elements With Maximum Frequency

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-elements-with-maximum-frequency/)

**My approach:** Sum counts equal to the largest count

**How I solved it:** I build a frequency array through max(nums), find its largest frequency, and sum every bin equal to that maximum. I add the frequency itself, not just one per qualifying value, because the answer counts all their occurrences.

**Time & space:** O(n+M) time and O(M) space, M=max(nums).

**Implementation note:** For counts 2,2,1, the answer is 4 rather than 2.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-09-28 16:53:59</summary>

`01_Accepted_20260928-165359.py`

```python
class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        l=[0]*(max(nums)+1)
        for i in nums:
            l[i]+=1
        t=max(l)
        s=0
        for i in l:
            if(i==t):
                s+=i
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3046"></a>

### 3046. Split the Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/split-the-array/)

**My approach:** Reject any value appearing more than twice

**How I solved it:** I count values and check whether any frequency exceeds two. Such a value cannot fit into two arrays that each contain it at most once. If all counts are at most two, split each duplicate across the arrays and distribute singletons to balance their sizes.

**Time & space:** O(n) expected time and O(u) space for u distinct values.

**Implementation note:** The even-length guarantee makes balancing the remaining singletons possible.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-27 16:21:43</summary>

`01_Accepted_20260827-162143.py`

```python
class Solution:
    def isPossibleToSplit(self, nums: List[int]) -> bool:
        d=dict()
        t=set()
        for i in nums:
            if i not in t:
                d[str(i)]=1
                t.add(i)
            else:
                d[str(i)]+=1
        io=0
        it=0
        ith=0
        for i in d:
            if(d[i]==1):
                io+=1
            elif(d[i]==2):
                it+=1
            else:
                ith+=1
        if(ith>0):
            return False
        return True
        
        


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3079"></a>

### 3079. Find the Sum of Encrypted Integers

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-sum-of-encrypted-integers/)

**My approach:** Replace each digit with that number's maximum digit

**How I solved it:** For each number I find its largest decimal digit, repeat that digit to the original length, parse the result, and add it. A one-digit input is already unchanged by this transformation.

**Time & space:** O(sum d\_i) bounded-digit work and O(max d\_i) temporary space.

**Implementation note:** Despite the problem title, this is a specified digit transformation, not a cryptographic encryption scheme.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-17 23:10:07</summary>

`01_Accepted_20260317-231007.py`

```python
class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        s=0
        for i in nums:
            if i<10:
                s+=i
                continue
            else:
                a=""
                b=max(list(str(i)))
                a=b*len(str(i))
                s+=int(a)
        return s


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3099"></a>

### 3099. Harshad Number

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/harshad-number/)

**My approach:** Test divisibility by the digit sum

**How I solved it:** I sum the decimal digits of x. If x is divisible by that sum, I return the sum; otherwise I return -1. Positive x guarantees a nonzero divisor.

**Time & space:** O(d) time and O(d) string space.

**Implementation note:** The output is the digit sum, not a Boolean, when x is a Harshad number.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 19:10:02</summary>

`01_Accepted_20260309-191002.py`

```python
class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        s=0
        for i in str(x):
            s+=int(i)
        if(x%s==0):
            return s
        return -1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3110"></a>

### 3110. Score of a String

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/score-of-a-string/)

**My approach:** Sum adjacent character-code differences

**How I solved it:** I first convert the string into an array of character codes. I then sum the absolute difference between each neighboring pair, stopping before the final index has no right neighbor. Both saved submissions are identical.

**Time & space:** O(n) time and O(n) auxiliary space.

**Implementation note:** The intermediate code array is unnecessary but is part of the actual implementation.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 21:59:45</summary>

`01_Accepted_20250803-215945.py`

```python
class Solution:
    def scoreOfString(self, s: str) -> int:
        a = [ord(x) for x in s]
        m=0
        for i in range(len(a)):
            if(i==len(s)-1):
                break
            m+=abs(a[i]-a[i+1])
        return m

```

</details>

<details>
<summary>Version 02 · Python · 2025-08-25 20:44:08</summary>

`02_Accepted_20250825-204408.py`

```python
class Solution:
    def scoreOfString(self, s: str) -> int:
        a = [ord(x) for x in s]
        m=0
        for i in range(len(a)):
            if(i==len(s)-1):
                break
            m+=abs(a[i]-a[i+1])
        return m

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3120"></a>

### 3120. Count the Number of Special Characters I

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-the-number-of-special-characters-i/)

**My approach:** Check both cases of every alphabet letter

**How I solved it:** I loop over all 26 letters, testing whether its uppercase and lowercase forms both occur in word. Each letter pair contributes one when both membership tests succeed.

**Time & space:** O(26\*n)=O(n) time and O(1) auxiliary space.

**Implementation note:** The code scans the string repeatedly instead of constructing a character set.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-11 13:26:04</summary>

`01_Accepted_20260811-132604.py`

```python
class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        a=65
        A=97
        s=0
        for i in range(26):
            if(chr(a) in word and chr(A) in word):
                s+=1
            a+=1
            A+=1
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3131"></a>

### 3131. Find the Integer Added to Array I

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-integer-added-to-array-i/)

**My approach:** Subtract corresponding minima

**How I solved it:** Adding a constant to every value shifts the minimum by that same constant, even if the arrays are rearranged. I return min(nums2)-min(nums1), which recovers the shift.

**Time & space:** O(n+m) time and O(1) space.

**Implementation note:** This relies on the guarantee that one array is formed by a uniform addition to the other.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-06 23:49:09</summary>

`01_Accepted_20260806-234909.py`

```python
class Solution:
    def addedInteger(self, nums1: List[int], nums2: List[int]) -> int:
        a=min(nums1)
        b=min(nums2)
        return b-a
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3158"></a>

### 3158. Find the XOR of Numbers Which Appear Twice

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-xor-of-numbers-which-appear-twice/)

**My approach:** XOR a value on its second appearance

**How I solved it:** I add first occurrences to a seen set. If a value is already present, I XOR it into the answer. Under the at-most-two-occurrences constraint, each duplicated value contributes exactly once and each singleton contributes nothing.

**Time & space:** O(n) expected time and O(u) space.

**Implementation note:** The method would need a frequency condition if values could appear more than twice.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-24 01:21:29</summary>

`01_Accepted_20260324-012129.py`

```python
class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        a=set()
        s=0
        for i in nums:
            if i not in a:
                a.add(i)
            else:
                s^= i
        return s

            

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3190"></a>

### 3190. Find Minimum Operations to Make All Elements Divisible by Three

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three/)

**My approach:** Count values not already divisible by three

**How I solved it:** A remainder of one can be fixed by subtracting one, and a remainder of two by adding one. Therefore every nonmultiple needs exactly one operation, while multiples need zero. I count the nonmultiples.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** Operations on different elements are independent, so their minimum counts add.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:41:03</summary>

`01_Accepted_20260122-184103.py`

```python
class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        s=0
        for i in nums:
            if(i%3!=0):
                s+=1
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3211"></a>

### 3211. Generate Binary Strings Without Adjacent Zeros

**Medium** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/generate-binary-strings-without-adjacent-zeros/)

**My approach:** Backtrack while forbidding a second zero

**How I solved it:** I recursively append 1 at every position, and append 0 only when the prefix is empty or does not end in 0. Completed length-n strings are collected. Each legal prefix is extended in every legal way, so all and only valid strings are generated. Both submissions are identical.

**Time & space:** O(n\*F\_(n+2)) output-sensitive time/space, where F counts Fibonacci growth; a loose bound is O(n\*2^n). Stack-held prefix strings can use O(n²) working space.

**Implementation note:** Immutable prefix concatenation copies strings at recursive steps.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-08-03 23:03:43</summary>

`01_Accepted_20250803-230343.py`

```python
class Solution:
    def validStrings(self, n: int) -> List[str]:
        result = []
        def backtrack(s):
            if len(s) == n:
                result.append(s)
                return
            backtrack(s + '1')
            if not s or s[-1] != '0':
                backtrack(s + '0')
        backtrack("")
        return result
```

</details>

<details>
<summary>Version 02 · Python · 2025-08-03 23:04:11</summary>

`02_Accepted_20250803-230411.py`

```python
class Solution:
    def validStrings(self, n: int) -> List[str]:
        result = []
        def backtrack(s):
            if len(s) == n:
                result.append(s)
                return
            backtrack(s + '1')
            if not s or s[-1] != '0':
                backtrack(s + '0')
        backtrack("")
        return result
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3217"></a>

### 3217. Delete Nodes From Linked List Present in Array

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/)

**My approach:** Unlink forbidden nodes using set membership

**How I solved it:** I convert nums to a set and scan the linked list. Matching nodes at the beginning advance head; matching later nodes are bypassed through prev.next. A retained node becomes prev. This preserves all allowed nodes in their original order.

**Time & space:** O(m+n) expected time and O(m) set space.

**Implementation note:** The counter s records whether any retained node has been seen, distinguishing head deletion from interior deletion.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-10 23:44:51</summary>

`01_Accepted_20260310-234451.py`

```python
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        c = head
        prev = None
        s = 0
        nums = set(nums)
        while(c):
            if(c.val in nums and s == 0):
                head = head.next
                c = head
                prev = None
                continue
            if(c.val in nums and s != 0):
                prev.next = c.next
                c = c.next
                continue
            prev = c
            c = c.next
            s += 1
        return head
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3232"></a>

### 3232. Find if Digit Game Can Be Won

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-if-digit-game-can-be-won/)

**My approach:** Compare digit-length group sums

**How I solved it:** I sum one-digit numbers, two-digit numbers, and any remaining numbers separately. Alice wins if choosing either of the first two groups gives a sum greater than all numbers left for the opponent.

**Time & space:** O(sum d\_i) digit-conversion work and O(max d\_i) temporary space.

**Implementation note:** The third accumulator keeps any other digit lengths on the opponent's side.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-17 22:16:43</summary>

`01_Accepted_20260317-221643.py`

```python
class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        sos=0
        sod=0
        sor=0
        for i in nums:
            if(len(str(i))==1):
                sos+=i
            elif(len(str(i))==2):
                sod+=i
            else:
                sor+=i
        if(sod>(sor+sos) or sos>(sod+sor)):
            return True
        return False
            

            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3248"></a>

### 3248. Snake in Matrix

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/snake-in-matrix/)

**My approach:** Build the numbered grid and simulate coordinates

**How I solved it:** I construct an n-by-n grid with cell value row\*n+column. Starting at (0,0), I update the column for LEFT/RIGHT and row for UP/DOWN, then return the value at the final coordinates.

**Time & space:** O(n²+c) time and O(n²) space, c=command count.

**Implementation note:** The grid allocation is unnecessary for the final row\*n+column calculation, but it is part of the submitted approach.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-04-03 13:07:27</summary>

`01_Accepted_20260403-130727.py`

```python
class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        grid = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                grid[i][j] = (i * n) + j
        posi=0
        posj=0
        for i in commands:
            if(i=="RIGHT"):
                posi+=1
            if(i=="LEFT"):
                posi-=1
            if(i=="UP"):
                posj-=1
            if(i=="DOWN"):
                posj+=1
        return grid[posj][posi]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3264"></a>

### 3264. Final Array State After K Multiplication Operations I

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/final-array-state-after-k-multiplication-operations-i/)

**My approach:** Repeated minimum selection and replacement

**How I solved it:** For each operation I locate the first occurrence of the current minimum and multiply it by multiplier. Python index returns the earliest matching position, which supplies the required tie-break. I return the mutated array after k operations.

**Time & space:** O(k\*n) time and O(1) auxiliary space.

**Implementation note:** The expression computes min/index more than once per operation, adding redundant scans without changing the asymptotic bound.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:51:52</summary>

`01_Accepted_20260122-185152.py`

```python
class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        for i in range(k):
            nums[nums.index(min(nums))]=nums[nums.index(min(nums))]*multiplier
        return nums
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3280"></a>

### 3280. Convert Date to Binary

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/convert-date-to-binary/)

**My approach:** Parse each date field and format it in base two

**How I solved it:** I slice out year, month, and day, convert each decimal field to an integer, then to binary without its 0b prefix. Joining the three representations with hyphens gives the requested format. The second submission compresses the same steps into one expression.

**Time & space:** O(1) time and space for the fixed ten-character date format.

**Implementation note:** Leading decimal zeroes disappear naturally during integer conversion.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 19:02:56</summary>

`01_Accepted_20260122-190256.py`

```python
class Solution:
    def convertDateToBinary(self, date: str) -> str:
        by=bin(int(date[0:4]))[2::]
        bm=bin(int(date[5:7]))[2::]
        bd=bin(int(date[8:10]))[2::]
        return str(by)+"-"+str(bm)+"-"+str(bd)
```

</details>

<details>
<summary>Version 02 · Python · 2026-01-22 19:03:36</summary>

`02_Accepted_20260122-190336.py`

```python
class Solution:
    def convertDateToBinary(self, date: str) -> str:
        return str(bin(int(date[0:4]))[2::])+"-"+str(bin(int(date[5:7]))[2::])+"-"+str(bin(int(date[8:10]))[2::])
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3300"></a>

### 3300. Minimum Element After Replacement With Digit Sum

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-element-after-replacement-with-digit-sum/)

**My approach:** Replace each value with its digit sum

**How I solved it:** For each input number I sum its decimal digits, overwrite the array entry, and update the minimum. The initial minimum uses the last original number, which is at least its own digit sum, so it cannot incorrectly undercut the true minimum for nonnegative inputs.

**Time & space:** O(sum d\_i) time and O(max d\_i) temporary space.

**Implementation note:** The original array is changed to digit sums.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 20:26:57</summary>

`01_Accepted_20260122-202657.py`

```python
class Solution:
    def minElement(self, nums: List[int]) -> int:
        m=nums[-1]
        for i in range(len(nums)):
            s=0
            a=list(str(nums[i]))
            for j in a:
                s+=int(j)
            nums[i]=s
            if s<m:
                m=s
        return m


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3345"></a>

### 3345. Smallest Divisible Digit Product I

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/smallest-divisible-digit-product-i/)

**My approach:** Search upward until the digit product is divisible

**How I solved it:** Starting at n, I compute the product of its decimal digits and test divisibility by t. A failure increments n and retries. The first success is minimal because candidates are visited in increasing order.

**Time & space:** O(d) bounded-candidate digit work: a multiple of ten occurs within ten candidates and has product zero; O(d) temporary space.

**Implementation note:** Zero is divisible by every allowed positive t, which guarantees quick termination.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-06 23:13:09</summary>

`01_Accepted_20260806-231309.py`

```python
class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        def a(m):
            s=str(m)
            p=1
            for i in s:
                p*=int(i)
            return p
        while(True):
            if(a(n)%t==0):
                return n
            else:
                n+=1
            
            
            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3432"></a>

### 3432. Count Partitions with Even Sum Difference

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-partitions-with-even-sum-difference/)

**My approach:** Test every split by summing both sides

**How I solved it:** For each split between elements I slice the left and right portions, sum both, and count an even difference. The length-two case is handled directly. Each legal nonempty split is tested once.

**Time & space:** O(n²) time and O(n) temporary space.

**Implementation note:** Parity of left-right equals parity of the total sum, so the answer could alternatively be determined from one total-sum scan.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-08 20:09:12</summary>

`01_Accepted_20260308-200912.py`

```python
class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        i,j=0,0
        if(len(nums)==2):
            if((nums[0]-nums[1])%2==0):
                return 1
            return 0
        while i!=len(nums)-1:
            suba=nums[0:i+1]
            subb=nums[i+1::]
            if((sum(suba)-sum(subb))%2==0):   
                j+=1
            i+=1
        return j

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3438"></a>

### 3438. Find Valid Pair of Adjacent Digits in String

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-valid-pair-of-adjacent-digits-in-string/)

**My approach:** Count digits, then scan adjacent qualifying pairs

**How I solved it:** I count digit frequencies and collect digit values whose count equals their numeric value. I scan adjacent characters and return the first pair of different digits that both qualify. Frequency validity is global, while adjacency is checked in original order.

**Time & space:** O(n) time and O(1) bounded-alphabet space.

**Implementation note:** The candidate list contains at most ten digit values, so membership there is constant-size work.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-26 22:50:49</summary>

`01_Accepted_20260826-225049.py`

```python
class Solution:
    def findValidPair(self, s: str) -> str:
        d=dict()
        t=set()
        for i in s:
            if(i not in t):
                d[i]=1
                t.add(i)
            else:
                d[i]+=1
        if(len(t)==1):
            return ""
        l=[]
        for i in d:
            if int(i)==d[i]:
                l.append(d[i])
        for i in range(len(s)-1):
            if(int(s[i]) in l and int(s[i+1]) in l and s[i]!=s[i+1]):
                return str(s[i])+str(s[i+1])
        return ""
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3467"></a>

### 3467. Transform Array by Parity

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/transform-array-by-parity/)

**My approach:** Count parities and emit sorted replacements

**How I solved it:** Every even input becomes 0 and every odd input becomes 1. I count the two categories and return all zeroes followed by all ones, which directly constructs the sorted transformed array.

**Time & space:** O(n) time and O(n) output space.

**Implementation note:** No comparison sort is needed because the output has only two possible values.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-13 14:37:29</summary>

`01_Accepted_20251013-143729.py`

```python
class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        e,o=0,0
        for i in nums:
            if i%2==0:
                e=e+1
            else:
                o=o+1
        arr=[0]*e+[1]*o
        return arr
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3498"></a>

### 3498. Reverse Degree of a String

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-degree-of-a-string/)

**My approach:** Multiply reversed alphabet rank by position

**How I solved it:** For each character I compute 26+97-ord(character), mapping a to 26 and z to 1. I multiply that rank by its one-based position and accumulate the products. Both submissions use the same formula.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The first submission prints per-character ranks; the second removes those debug prints.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-27 22:38:43</summary>

`01_Accepted_20260327-223843.py`

```python
class Solution:
    def reverseDegree(self, s: str) -> int:
        j=0
        for i in range(len(s)):
            j+=(26+97-ord(s[i]))*(i+1)
            print(s[i],26+97-ord(s[i]))
        return j


```

</details>

<details>
<summary>Version 02 · Python · 2026-03-27 22:39:12</summary>

`02_Accepted_20260327-223912.py`

```python
class Solution:
    def reverseDegree(self, s: str) -> int:
        j=0
        for i in range(len(s)):
            j+=(26+97-ord(s[i]))*(i+1)
        return j


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3512"></a>

### 3512. Minimum Operations to Make Array Sum Divisible by K

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-operations-to-make-array-sum-divisible-by-k/)

**My approach:** Reduce the total to the previous multiple of k

**How I solved it:** Each allowed decrement lowers the total sum by one. If total has remainder r modulo k, exactly r decrements reach the nearest lower multiple. The code returns that remainder, with explicit cases for zero remainder and total below k.

**Time & space:** O(n) time for sum and O(1) space.

**Implementation note:** The explicit branches are equivalent to returning sum(nums)%k.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 18:19:14</summary>

`01_Accepted_20260122-181914.py`

```python
class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        a=sum(nums)
        if(a%k==0):
            return 0
        elif(a<k):
            return a
        else:
            return a%k
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3516"></a>

### 3516. Find Closest Person

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-closest-person/)

**My approach:** Compare squared distances to the destination

**How I solved it:** I compare (z-x)² and (z-y)². Squaring preserves the ordering of nonnegative distances while removing the need for absolute values. I return the closer person's number or zero for a tie.

**Time & space:** O(1) time and O(1) space.

**Implementation note:** The two people are assumed to move at the same speed.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-08 19:45:11</summary>

`01_Accepted_20260308-194511.py`

```python
class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        if((z-x)**2>(z-y)**2):
            return 2
        elif((z-x)**2<(z-y)**2):
            return 1
        return 0
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3536"></a>

### 3536. Maximum Product of Two Digits

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-product-of-two-digits/)

**My approach:** Sort digits and multiply the largest two

**How I solved it:** I extract decimal digits into an integer list, sort it, and multiply its two largest entries. Nonnegative digits make this pair maximize the product, including repeated digits.

**Time & space:** O(d log d) time and O(d) space.

**Implementation note:** The final bare return would give None for a one-digit input, which is outside the problem's at-least-two-digit range.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 22:23:27</summary>

`01_Accepted_20260309-222327.py`

```python
class Solution:
    def maxProduct(self, n: int) -> int:
        a=[]
        for i in str(n):
            a.append(int(i))
        a.sort()
        if(len(a)>=2):
            return a[-1]*a[-2]
        return 
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3541"></a>

### 3541. Find Most Frequent Vowel and Consonant

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-most-frequent-vowel-and-consonant/)

**My approach:** Take separate maxima over vowel and consonant bins

**How I solved it:** I count lowercase letters by alphabet index. I select the largest count at vowel indices and the largest count across all remaining index ranges, then add them. Zero-filled bins naturally handle an absent vowel or consonant category.

**Time & space:** O(n) time and O(1) space for 27 fixed bins.

**Implementation note:** The extra final bin remains zero and does not affect the maximum.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-27 22:27:01</summary>

`01_Accepted_20260327-222701.py`

```python
class Solution:
    def maxFreqSum(self, s: str) -> int:
        a=[0]*27
        for i in s:
            a[ord(i)-97]+=1
        b=max(a[0],a[4],a[8],a[14],a[20])
        c=max(max(a[1:4]),max(a[5:8]),max(a[9:14]),max(a[15:20]),max(a[21:27]))
        return b+c
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3550"></a>

### 3550. Smallest Index With Digit Sum Equal to Index

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/smallest-index-with-digit-sum-equal-to-index/)

**My approach:** Return the first matching index

**How I solved it:** I scan indices from zero upward, sum the decimal digits of nums\[i\], and compare with i. Returning immediately on equality guarantees the smallest valid index; otherwise I return -1.

**Time & space:** O(sum d\_i) time and O(max d\_i) temporary space.

**Implementation note:** The generator used by sum avoids an additional list of digit values.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 21:39:01</summary>

`01_Accepted_20260309-213901.py`

```python
class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if i ==sum(int(d) for d in str(nums[i])):
                return i
        return -1
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3582"></a>

### 3582. Generate Tag for Video Caption

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/generate-tag-for-video-caption/)

**My approach:** Build a length-limited camel-case hashtag

**How I solved it:** I split the caption into words, begin with #, lowercase the first word, and capitalize only the first letter of each subsequent word while lowercasing its remainder. Once the result reaches 100 characters, I truncate and stop.

**Time & space:** O(n) split/case-processing work for the constrained caption plus bounded output concatenation; O(n) space.

**Implementation note:** The problem guarantees only English letters and spaces, so splitting removes the only permitted nonletter characters.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-31 16:48:25</summary>

`01_Accepted_20260831-164825.py`

```python
class Solution:
    def generateTag(self, caption: str) -> str:
        l = caption.split()
        s = "#"
        for i in range(len(l)):
            if i == 0:
                s += l[i].lower()
            else:
                s += l[i][0].upper() + l[i][1:].lower()
            if len(s) >= 100:
                s = s[:100]
                break
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3622"></a>

### 3622. Check Divisibility by Digit Sum and Product

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/check-divisibility-by-digit-sum-and-product/)

**My approach:** Combine digit sum and digit product

**How I solved it:** I compute the decimal digit sum and product, then test whether n is divisible by their sum. Both aggregates use every digit once; a zero digit makes only the product zero.

**Time & space:** O(d) time and O(d) string space.

**Implementation note:** Positive n guarantees the digit sum, and therefore the combined divisor, is positive.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-09 21:49:45</summary>

`01_Accepted_20260309-214945.py`

```python
class Solution:
    def checkDivisibility(self, n: int) -> bool:
        a=sum(int(d) for d in str(n))
        p=1
        for d in str(n):
            p*=int(d)
        if(n%(a+p)==0):
            return True
        return False
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3658"></a>

### 3658. GCD of Odd and Even Sums

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/gcd-of-odd-and-even-sums/)

**My approach:** Use formulas for odd and even sums

**How I solved it:** The first n odd positive integers sum to n², and the first n even positive integers sum to n(n+1). I pass those values to math.gcd to obtain the answer without enumerating either sequence.

**Time & space:** O(log n) standard arithmetic-operation bound for gcd, O(1) scalar space for bounded inputs.

**Implementation note:** The result also simplifies to n because consecutive integers n and n+1 are coprime. math is assumed available.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-08 23:19:28</summary>

`01_Accepted_20260308-231928.py`

```python
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        return math.gcd(n**2,n*(n+1))


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3663"></a>

### 3663. Find The Least Frequent Digit

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-the-least-frequent-digit/)

**My approach:** Choose the least frequent present digit

**How I solved it:** I count digits in ten bins, then scan from 0 to 9. I skip zero-frequency bins and replace the answer only for a strictly smaller positive count. Ascending scan order preserves the smallest digit on a tie.

**Time & space:** O(d+10) time and O(d) temporary string space plus ten bins.

**Implementation note:** A one-digit input is returned immediately.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 17:00:47</summary>

`01_Accepted_20260122-170047.py`

```python
class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        if n < 10:
            return n
        s = [0] * 10
        for i in str(n):
            s[int(i)] += 1
        m = len(str(n))
        n = -1
        for i in range(10):
            if s[i] != 0 and (n == -1 or s[i] < m):
                m = s[i]
                n = i
        return n

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3668"></a>

### 3668. Restore Finishing Order

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/restore-finishing-order/)

**My approach:** Filter the finishing order by friend membership

**How I solved it:** I scan the complete finishing order and append a participant if present in the friends list. Filtering in this order retains the friends' relative finishing order.

**Time & space:** O(n\*f) time and O(f) output space, f=number of friends.

**Implementation note:** The membership container is a list; using a set would reduce expected lookup cost.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-13 14:33:56</summary>

`01_Accepted_20251013-143356.py`

```python
class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        fr=[]
        for i in order:
            if i in friends:
                fr.append(i)
        return fr
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3675"></a>

### 3675. Minimum Operations to Transform String

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-operations-to-transform-string/)

**My approach:** Maximum forward alphabet distance to a

**How I solved it:** For each letter I compute its cyclic forward distance to a and return the maximum. A letter with the longest route supplies a lower bound. Processing letters forward lets groups merge when they meet, so shorter routes can be absorbed into that longest chain of operations.

**Time & space:** O(n) time and O(1) auxiliary space.

**Implementation note:** The modulo makes a itself contribute zero rather than 26.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-06-01 11:15:50</summary>

`01_Accepted_20260601-111550.py`

```python
class Solution:
    def minOperations(self, s: str) -> int:
        return max((26 - (ord(c) - ord('a'))) % 26 for c in s)
                

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3697"></a>

### 3697. Compute Decimal Representation

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/compute-decimal-representation/)

**My approach:** Emit nonzero decimal place contributions

**How I solved it:** I scan digits left to right and multiply each nonzero digit by 10 to the power of its position from the right. These terms add back to n. Descending place order produces the required descending decimal components.

**Time & space:** O(d) bounded-number iterations and O(d) storage, with large-power arithmetic additional if generalized.

**Implementation note:** Zero digits are skipped rather than emitted as zero components.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 17:11:14</summary>

`01_Accepted_20260122-171114.py`

```python
class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        i=list(str(n))
        b=[]
        for j in range(len(i)):
            if(i[j]=="0"):
                continue
            b.append(int(i[j])*(pow(10,len(i)-1-j)))
        return b
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3701"></a>

### 3701. Compute Alternating Sum

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/compute-alternating-sum/)

**My approach:** Subtract the odd-index sum from the even-index sum

**How I solved it:** I scan with an index counter, add even-indexed values to e and odd-indexed values to o, then return e-o. This is exactly the alternating sequence plus, minus, plus, minus starting at index zero.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The one-element branch returns that element directly.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-03 23:15:40</summary>

`01_Accepted_20260803-231540.py`

```python
class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        e=0
        o=0
        c=0
        if(len(nums)>1):
            for i in nums:
                if(c%2==0):
                    e+=i
                else:
                    o+=i
                c+=1
            return e-o
        else:
            return nums[0]


            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3707"></a>

### 3707. Equal Score Substrings

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/equal-score-substrings/)

**My approach:** Compare each prefix score with its complement

**How I solved it:** I score letters as a=1 through z=26 and compute the total. While scanning all split positions except after the final character, I accumulate the left score and compare it with total-left. Equality finds two nonempty equal-score substrings.

**Time & space:** O(n) time and O(1) space.

**Implementation note:** The fixed total avoids recomputing the right substring's score at each split.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2025-10-11 20:23:30</summary>

`01_Accepted_20251011-202330.py`

```python
class Solution:
    def scoreBalance(self, s: str) -> bool:
        def score(c: str) -> int:
            return ord(c) - ord('a') + 1
        total = sum(score(c) for c in s)
        left = 0
        for i in range(len(s) - 1):
            left += score(s[i])
            if left == total - left:
                return True
        return False

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3708"></a>

### 3708. Longest Fibonacci Subarray

**Medium** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/longest-fibonacci-subarray/)

**My approach:** Track consecutive valid Fibonacci triples

**How I solved it:** I scan every consecutive triple. If the first two sum to the third, I extend a counter; otherwise I reset it. A run of c overlapping valid triples spans c+2 elements, so max(counter\_history)+2 gives the longest Fibonacci subarray. The later submission removes debug prints.

**Time & space:** O(n) time and O(n) history-list space.

**Implementation note:** The problem guarantees at least three entries. Reusing this implementation for shorter arrays would require a base case; a running maximum would remove the history array.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-04 14:17:47</summary>

`01_Accepted_20260804-141747.py`

```python
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        c=0
        l=[]
        for i in range(len(nums)-2):
            if(nums[i]+nums[i+1]==nums[i+2]):
                c+=1
            else:
                c=0
            l.append(c)
            print (c)
        print(l)
        return max(l)+2

```

</details>

<details>
<summary>Version 02 · Python · 2026-08-04 14:19:24</summary>

`02_Accepted_20260804-141924.py`

```python
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        c=0
        l=[]
        for i in range(len(nums)-2):
            if(nums[i]+nums[i+1]==nums[i+2]):
                c+=1
            else:
                c=0
            l.append(c)
        return max(l)+2

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3712"></a>

### 3712. Sum of Elements With Frequency Divisible by K

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/sum-of-elements-with-frequency-divisible-by-k/)

**My approach:** Sum whole frequency groups divisible by k

**How I solved it:** I count values in fixed bins. When a value's frequency is divisible by the parameter, I add that many copies of the value and mark it processed so later occurrences do not add it again.

**Time & space:** O(n) time and up to O(n) temporary space from repeated-value lists; fixed bins and seen values are bounded.

**Implementation note:** sum(\[value\]\*frequency) could be replaced with value\*frequency to avoid the temporary list.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-04 14:32:54</summary>

`01_Accepted_20260804-143254.py`

```python
class Solution:
    def sumDivisibleByK(self, nums: List[int], l: int) -> int:
        k=[0]*101
        n=0
        t=set()
        for i in nums:
            k[i]+=1
        for i in nums:
            if(k[i] % l==0 and i not in t):#1 2 2 3 3 3 3 4
                n+=sum([i]*k[i])   #n+=sum of []
                t.add(i)
        return n


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3718"></a>

### 3718. Smallest Missing Multiple of K

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/smallest-missing-multiple-of-k/)

**My approach:** Test positive multiples in order

**How I solved it:** I test k,2k,3k,... and return the first absent from nums. Since only n array values exist, one of the first n+1 multiples must be missing, guaranteeing termination.

**Time & space:** O(n²) worst-case time with list membership and O(1) auxiliary space.

**Implementation note:** A set would reduce the expected search cost to linear overall.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-04 14:39:00</summary>

`01_Accepted_20260804-143900.py`

```python
class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        a=1
        while(True):
            if(a*k not in nums):
                return a*k
            a+=1


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3726"></a>

### 3726. Remove Zeros in Decimal Representation

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/remove-zeros-in-decimal-representation/)

**My approach:** Rebuild the number using only nonzero digits

**How I solved it:** I scan the decimal representation and, for each nonzero digit, update result=result\*10+digit. Skipping zeroes removes them while preserving the relative order of every retained digit.

**Time & space:** O(d) digit iterations and O(d) string space under bounded arithmetic.

**Implementation note:** The one-digit case returns directly, including zero if supplied.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 17:04:58</summary>

`01_Accepted_20260122-170458.py`

```python
class Solution:
    def removeZeros(self, n: int) -> int:
        b=0
        if n<10:
            return n
        else:
            for i in str(n):
               if(i!="0"):
                   b=b*10+int(i)
            return b
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3727"></a>

### 3727. Maximum Alternating Sum of Squares

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-alternating-sum-of-squares/)

**My approach:** Give positive slots the largest squared magnitudes

**How I solved it:** I replace negative values by their magnitudes and sort. There are ceil(n/2) positive positions in the alternating sum and floor(n/2) negative positions, so I add the squares of the larger half and subtract those of the smaller half.

**Time & space:** O(n log n) time and O(n) worst-case sort workspace.

**Implementation note:** The input is changed to sorted magnitudes, and the submission prints it afterward.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-04 14:53:47</summary>

`01_Accepted_20260804-145347.py`

```python
class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if(nums[i]<0):
                nums[i]*=-1
        nums.sort()
        s=0
        n=len(nums)
        for i in range(n//2,n):
            s+=nums[i]**2
        for i in range(n//2):
            s-=nums[i]**2
        print(nums)
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3731"></a>

### 3731. Find Missing Elements

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/find-missing-elements/)

**My approach:** Scan the entire span for absent values

**How I solved it:** I test every integer between min(nums) and max(nums), appending those absent from the list. Increasing candidate order naturally returns missing values sorted.

**Time & space:** O(R\*n) time and O(R) output space, R=max-min+1.

**Implementation note:** Using a set for presence checks would avoid a full list scan per candidate.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-04 14:56:09</summary>

`01_Accepted_20260804-145609.py`

```python
class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        l=[]
        for i in range(min(nums),max(nums)+1):
            if i not in nums:
                l.append(i)
        return l
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3732"></a>

### 3732. Maximum Product of Three Elements After One Replacement

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/)

**My approach:** Keep the two largest magnitudes and use an extreme replacement

**How I solved it:** I store each magnitude with its sign, sort descending, and keep three entries. I replace one smallest magnitude among those three by 100000 in the product, leaving the two greatest original magnitudes. The replacement's sign can be chosen to make the product nonnegative under the allowed replacement range.

**Time & space:** O(n log n) time and O(n) space.

**Implementation note:** The code calculates only the optimal product, not a replacement index or signed replacement value. The 100000 constant comes from the permitted value range.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-04 17:07:58</summary>

`01_Accepted_20260804-170758.py`

```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        neg=[]
        pos=[]
        full=[]
        for i in nums:
            if i!=0:
                full.append([abs(i),i//abs(i)])
            else:
                full.append([0,1])
        full.sort()
        full=full[-1::-1]
        full=full[0:3]
        nw=min(full)
        s=1
        t=0
        for i in full:
            if i[0]==nw[0] and t==0:
                s*=100000
                t=1
                continue
            s*=i[0]
        return s


            
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3736"></a>

### 3736. Minimum Moves to Equal Array Elements III

**Easy** · Python · 2 submissions · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-iii/)

**My approach:** Raise every value to the maximum

**How I solved it:** Only increments are allowed, so the smallest attainable common target is the original maximum. The first version literally increments each smaller entry until it reaches that target. The second adds max-value directly to the move count without changing the array.

**Time & space:** First: O(n+D) time, D=total increments, and O(1) space. Second: O(n) time and O(1) space.

**Implementation note:** Only the first submission mutates all entries to the maximum.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 16:34:57</summary>

`01_Accepted_20260122-163457.py`

```python
class Solution:
    def minMoves(self, nums: List[int]) -> int:
        a=max(nums)
        i,c=0,0
        while(i!=len(nums)):
            if(nums[i]==a):
                i+=1
            else:
                nums[i]+=1
                c+=1
        return c
```

</details>

<details>
<summary>Version 02 · Python · 2026-01-22 16:36:16</summary>

`02_Accepted_20260122-163616.py`

```python
class Solution:
    def minMoves(self, nums: List[int]) -> int:
        a=max(nums)
        i,c=0,0
        while(i!=len(nums)):
            if(nums[i]==a):
                i+=1
            else:
                c+=a-nums[i]
                i+=1
        return c
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3745"></a>

### 3745. Maximize Expression of Three Elements

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximize-expression-of-three-elements/)

**My approach:** Use two greatest values and one smallest

**How I solved it:** I remove one maximum, find the maximum of the remaining list as the second positive term, and find its minimum as the subtractive term. Taking larger positive terms and a smaller negative term maximizes a+b-c using three positions.

**Time & space:** O(n) time and O(1) auxiliary space.

**Implementation note:** The function removes one element from the input. Equal extreme values can still correspond to distinct positions under the n\>=3 guarantee.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-04 22:29:27</summary>

`01_Accepted_20260804-222927.py`

```python
class Solution:
    def maximizeExpressionOfThree(self, num: List[int]) -> int:
        t=max(num)
        num.remove(t)
        s=max(num)
        q=min(num)
        return t+s-q

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3750"></a>

### 3750. Minimum Number of Flips to Reverse Binary String

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/minimum-number-of-flips-to-reverse-binary-string/)

**My approach:** Count mismatches with the reversed bit string

**How I solved it:** I format n as binary without its prefix, reverse that bit string, and count positions where the two differ. Each mismatching position needs exactly one bit flip and each matching position needs none.

**Time & space:** O(b) time and O(b) space, b=bit length.

**Implementation note:** Each asymmetric mirrored pair contributes two flips because both target positions differ.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-22 16:30:00</summary>

`01_Accepted_20260122-163000.py`

```python
class Solution:
    def minimumFlips(self, n: int) -> int:
        bin1=str(bin(n))[2::]
        bin2=str(bin1)[::-1]
        c=0
        for i in range(len(bin1)):
            if(bin1[i]!=bin2[i]):
                c+=1
        return c
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3754"></a>

### 3754. Concatenate Non-Zero Digits and Multiply by Sum I

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/)

**My approach:** Concatenate nonzero digits and multiply by their sum

**How I solved it:** I collect nonzero decimal digits in order while adding them to a digit sum. I parse the collected text and multiply by that sum. One-digit inputs return n\*n, also covering zero.

**Time & space:** O(d²) conservative concatenation time and O(d) space, with big-integer costs additional if generalized.

**Implementation note:** Zero digits contribute neither to the concatenated number nor to the digit sum.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-21 22:43:38</summary>

`01_Accepted_20260121-224338.py`

```python
class Solution:
    def sumAndMultiply(self, n: int) -> int:
        s=""
        sm=0
        if n<10:
            return n*n
        for i in str(n):
            if i!="0":
                s+=i
                sm+=int(i)
        return int(s)*sm
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3760"></a>

### 3760. Maximum Substrings With Distinct Start

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-substrings-with-distinct-start/)

**My approach:** Count distinct starting letters available

**How I solved it:** I return the number of distinct characters. Every substring needs a different first character, so that count is an upper bound. Starting a new substring at the first occurrence of each newly encountered character constructs that many substrings, reaching the bound.

**Time & space:** O(n) expected time and O(u) space for u distinct characters.

**Implementation note:** This counts the maximum possible partition size without explicitly constructing the partition.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-11 00:42:37</summary>

`01_Accepted_20260311-004237.py`

```python
class Solution:
    def maxDistinct(self, s: str) -> int:
        return len(set(s))
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3780"></a>

### 3780. Maximum Sum of Three Numbers Divisible by Three

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/maximum-sum-of-three-numbers-divisible-by-three/)

**My approach:** Keep the best three values in each remainder class

**How I solved it:** I maintain three size-three min-heaps for remainders 0,1,2, initially padded with zero sentinels. A divisible triple must use remainders (0,0,0), (1,1,1), (2,2,2), or (0,1,2). I compare the best feasible sum for each pattern and return the maximum.

**Time & space:** O(n) time because heap size is fixed at three; O(1) auxiliary space.

**Implementation note:** Zero sentinels rely on positive inputs. heappushpop is referenced without a local import.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-15 23:13:48</summary>

`01_Accepted_20260815-231348.py`

```python
class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        mx = lambda x, y: x if x > y else y
        heaps = [[0] * 3 for _ in range(3)]
        for num in nums:
            heappushpop(heaps[num % 3], num)

        triplet = [max(x) for x in heaps]

        if 0 in triplet: ans = 0
        else: ans = sum(triplet)    

        for heap in heaps:
            if heap[0] == 0: continue
            ans = mx(ans, sum(heap))

        return ans
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3783"></a>

### 3783. Mirror Distance of an Integer

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/mirror-distance-of-an-integer/)

**My approach:** Reconstruct the reversed decimal integer

**How I solved it:** I reverse the digit-character list and accumulate its digits with value=value\*10+digit. I then return abs(original-reversed), the required mirror distance.

**Time & space:** O(d) digit iterations and O(d) space under bounded arithmetic.

**Implementation note:** Trailing zeroes of the original become leading zeroes and vanish during integer reconstruction.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-01-21 22:38:22</summary>

`01_Accepted_20260121-223822.py`

```python
class Solution:
    def mirrorDistance(self, n: int) -> int:
        a=list(str(n))
        a.reverse()
        b=0
        for i in a:
            b=b*10+int(i)
        return abs(n-b)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3794"></a>

### 3794. Reverse String Prefix

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/reverse-string-prefix/)

**My approach:** Reverse the first k characters only

**How I solved it:** I build the first k characters into x, reverse x, and concatenate the untouched suffix s\[k:\]. Reversing one character needs no change, so k=1 returns immediately.

**Time & space:** O(k²+n) conservative concatenation time and O(n) space.

**Implementation note:** Directly reversing s\[:k\] would avoid building x one character at a time.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-03-27 22:04:48</summary>

`01_Accepted_20260327-220448.py`

```python
class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        x=""
        y=""
        if k==1:
            return s
        else:
            for i in range(k):
                x+=s[i]
            return x[::-1]+s[k::]
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3894"></a>

### 3894. Traffic Signal Color

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/traffic-signal-color/)

**My approach:** Use exact timer branches

**How I solved it:** The code returns Green only for timer==0, Orange only for timer==30, Red for 30\<timer\<=90, and Invalid otherwise. These branches are checked in order and make the implemented boundary behavior explicit.

**Time & space:** O(1) time and O(1) space.

**Implementation note:** Values 1..29 returning Invalid is explicitly required by this problem; the branches match its rules rather than a general traffic-light cycle.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-13 23:19:08</summary>

`01_Accepted_20260813-231908.py`

```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if(timer==0):
            return "Green"
        elif(timer==30):
            return "Orange"
        elif(timer>30 and timer<=90):
            return "Red"
        else:
            return "Invalid"
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3895"></a>

### 3895. Count Digit Appearances

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/count-digit-appearances/)

**My approach:** Count every matching decimal digit occurrence

**How I solved it:** For each number I form its decimal string. If the target digit occurs, I scan its characters and increment for every match. Repeated occurrences in the same number each contribute separately.

**Time & space:** O(sum d\_i) time and O(max d\_i) temporary space.

**Implementation note:** The initial membership test is redundant because the following character scan could count zero matches naturally.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-18 16:57:22</summary>

`01_Accepted_20260818-165722.py`

```python
class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        t=0
        for i in nums:
            s=str(i)
            if(str(digit) in s):
                for j in s:
                    if(j==str(digit)):
                        t+=1
        return t
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3925"></a>

### 3925. Concatenate Array With Reverse

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/concatenate-array-with-reverse/)

**My approach:** Append a reversed snapshot

**How I solved it:** I make a reversed copy of nums and append each copied value to the original array. The snapshot has fixed length, so appending does not extend the iteration and the final array is original followed by its reversal.

**Time & space:** O(n) time and O(n) auxiliary space plus the expanded input.

**Implementation note:** The original list is modified and returned.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-06 23:52:40</summary>

`01_Accepted_20260806-235240.py`

```python
class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        b=nums[-1::-1]
        for i in b:
            nums.append(i)
        return nums
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3940"></a>

### 3940. Limit Occurrences in Sorted Array

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/limit-occurrences-in-sorted-array/)

**My approach:** Cap frequency bins and emit in value order

**How I solved it:** I count values in bins from zero to max(nums), cap every count at k, then append each value its capped number of times. Ascending bin order produces a sorted output with at most k occurrences per value.

**Time & space:** O(n+M) time and O(M+n) working/output space, M=max(nums).

**Implementation note:** The indexing assumes nonnegative values and does not exploit the already-sorted input.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-06 23:45:50</summary>

`01_Accepted_20260806-234550.py`

```python
class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        l=[0]*(max(nums)+1)
        t=[]
        for i in nums:
            l[i]+=1
        for i in range(len(l)):
            if(l[i]>k):
                l[i]=k
            for j in range(l[i]):
                t.append(i)
        return t

```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3941"></a>

### 3941. Password Strength

**Medium** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/password-strength/)

**My approach:** Score each distinct character once

**How I solved it:** I keep a seen set so repeated characters contribute no additional points. A first-seen lowercase letter adds 1, uppercase adds 2, a digit adds 3, and one of !@#$ adds 5; other characters add nothing.

**Time & space:** O(n) time and O(u) space for u distinct characters.

**Implementation note:** This is the problem's scoring rule, not a general real-world password-security assessment.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-27 16:04:35</summary>

`01_Accepted_20260827-160435.py`

```python
class Solution:
    def passwordStrength(self, st: str) -> int:
        a=["abcdefghijklmnopqrstuvwxyz","ABCDEFGHIJKLMNOPQRSTUVWXYZ","0123456789","!@#$"]
        s=0
        t=set()
        for i in st:
            if i not in t:
                t.add(i)
                if i in a[0]:
                    s+=1
                elif i in a[1]:
                    s+=2
                elif i in a[2]:
                    s+=3
                elif i in a[3]:
                    s+=5
                else:
                    continue
        return s


```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3945"></a>

### 3945. Digit Frequency Score

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/digit-frequency-score/)

**My approach:** Weight digit frequencies by their values

**How I solved it:** I count decimal digits in ten bins, then sum digit\*frequency over all digits. Each occurrence contributes its own digit value, so this is equivalent to the ordinary digit sum.

**Time & space:** O(d+10) time and O(d) string space plus ten bins.

**Implementation note:** The frequency table makes the weighted-score definition explicit.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-13 23:21:19</summary>

`01_Accepted_20260813-232119.py`

```python
class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        l=[0]*10
        s=0
        for i in str(n):
            l[int(i)]+=1
        for i in range(len(l)):
            s+=i*l[i]
        return s
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-3986"></a>

### 3986. Number of Elapsed Seconds Between Two Times

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/number-of-elapsed-seconds-between-two-times/)

**My approach:** Convert component differences to seconds

**How I solved it:** I split both times into hours, minutes, and seconds. I sum start-minus-end for each component weighted by 3600, 60, and 1, then take the absolute value. With endTime not earlier than startTime, this equals end seconds minus start seconds.

**Time & space:** O(1) time and O(1) space for fixed HH:MM:SS input.

**Implementation note:** This is elapsed difference, not an inclusive endpoint count, and it does not model crossing midnight.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-29 15:26:05</summary>

`01_Accepted_20260829-152605.py`

```python
class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        l=startTime.split(":")
        t=endTime.split(":")
        i=0
        s=0
        for i in range(len(l)):
            if i==0:
                s+=(int(l[i])-int(t[i]))*60*60
            elif i==1:
                s+=(int(l[i])-int(t[i]))*60
            else:
                s+=(int(l[i])-int(t[i]))
        return abs(s)
```

</details>

[↑ Back to index](#problem-index)

---

<a id="problem-4020"></a>

### 4020. Elevator Requests I

**Easy** · Python · 1 submission · [Open problem on LeetCode ↗](https://leetcode.com/problems/elevator-requests-i/)

**My approach:** Accumulate travel between consecutive requests

**How I solved it:** I start at floor zero. For each requested floor I add the absolute difference from the current floor, then update the current floor. Summing these segment distances gives the elevator's total movement in request order.

**Time & space:** O(r) time and O(1) space, r=request count.

**Implementation note:** The parameter n is unused; the implementation assumes requests satisfy the problem's floor constraints.

**My original code** — *Preserved from the accepted-submission export. Expand any version below.*

<details>
<summary>Version 01 · Python · 2026-08-31 16:15:29</summary>

`01_Accepted_20260831-161529.py`

```python
class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        s=0
        c=0
        for i in requests:
            s+=abs(i-c)
            c=i
        return s
```

</details>

[↑ Back to index](#problem-index)

---

## About this guide

*About this guide · verification and complexity conventions*

These explanations were reconstructed from the submitted source with AI assistance. First-person wording describes the visible implementation, not a claim about the author's original thought process. Earlier and later approaches are distinguished where they differ. No submitted code has been rewritten.

Difficulty labels were checked against official LeetCode problem pages on 19 December 2026, using retrieved pages/search results and direct browser verification for three remaining entries. Search results may reflect cached pages. Each problem links to its official statement; the full statements and editorials are not reproduced.

Complexity describes this code, not the best known solution. Hash-table bounds are expected-time bounds; array/string length variables are defined in each note. Auxiliary space excludes the output when stated separately. Python sorting can use O(n) temporary storage even when called in place. Repeated immutable-string concatenation is given a conservative copying bound; interpreter optimizations can improve particular cases. Big-integer and floating-point shortcuts are identified instead of treating every operation as free.

The export labels all 349 files Accepted. This package does not independently rejudge them against LeetCode's hidden tests. All 328 Python files were parsed for syntax without executing them. LeetCode supplies types, APIs, and sometimes imports: these are judge snippets, not necessarily standalone scripts. SQL execution cost depends on its query plan. Read REVIEW\_NOTES.md for known side effects, environment assumptions, and constraint mismatches.

How to use: select a problem from the left, filter by difficulty or language, and expand the code versions. Read all filtered shows every matching explanation for printing. Source code is printed only when its version is expanded. This file is self-contained and works offline; only official problem links need internet access.

---

<sub>Prepared 19 December 2026 · Explanations from source review · Original submission bytes preserved · No new hidden-test judge run</sub>
